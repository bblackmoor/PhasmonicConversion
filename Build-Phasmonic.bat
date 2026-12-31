@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PHAS_FILE=%~f0"
set "PHAS_MODE=%~1"
powershell.exe -NoLogo -NoProfile -Command "$s=[IO.File]::ReadAllText($env:PHAS_FILE); & ([scriptblock]::Create(($s -split '(?m)^# POWERSHELL\r?$',2)[1]))"
if errorlevel 1 (
  if /i not "%PHAS_MODE%"=="--check" pause
  exit /b 1
)
exit /b 0
# POWERSHELL
$ErrorActionPreference='Stop'
$env:Path += ";$env:ProgramFiles\Pandoc;$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64;$env:ProgramFiles\MiKTeX\miktex\bin\x64"
$check=$env:PHAS_MODE -eq '--check'
$root=Split-Path -LiteralPath $env:PHAS_FILE
if(!(Get-Command git.exe -ErrorAction SilentlyContinue)){throw 'Git is required to name the PDF. Install Git for Windows and retry.'}
$count = & git.exe -C $root rev-list --first-parent --count HEAD
if($LASTEXITCODE -ne 0 -or $count -notmatch '^\d+$'){throw 'Cannot determine the Git revision number.'}
$revision = ([int]$count).ToString('D6')
$out=Join-Path $root "Phasmonic-Conversion-r$revision.pdf"
Write-Host "Output: $out"
$chapterIds='00','01','01a','02','03','04'
$tmp=New-Item -ItemType Directory -Path (Join-Path $env:TEMP ([guid]::NewGuid().ToString()))
try {
  if (!(Get-Command pandoc.exe -ErrorAction SilentlyContinue)) {throw 'Install Pandoc first.'}
  $book=foreach($id in $chapterIds){
    $dir=@(Get-ChildItem -LiteralPath (Join-Path $root 'Phasmonic Conversion') -Directory -Filter "$id - *")
    if($dir.Count -ne 1){throw "Expected one folder for $id"}
    $file=Join-Path $dir[0].FullName ($dir[0].Name+'.md')
    Write-Host "Reading $file"
    $md=[IO.File]::ReadAllText($file) -replace '(?s)\A---\r?\n.*?\r?\n---\r?\n',''
    $md=$md.Trim()
    if($md -notmatch '^# '){throw "Missing main heading in $file"}
    $md=$md -replace '\[\[[^]\r\n|]+\|([^]\r\n]+)\]\]','$1' -replace '\[\[#?([^]\r\n]+)\]\]','$1'
    if($id -eq '01a'){$md=$md -replace '(?m)^## ',("\clearpage"+[Environment]::NewLine+[Environment]::NewLine+'## ')}
    $md=$md -replace '(?m)(?<!\A)^(#{1,5}) ', '#$1 '
    # Separate quoted tables and lists from their Obsidian callout labels.
    $md -replace '(?m)^(> \[![^\r\n]+)\r?\n(?=> (?:\||[-*+] ))', ("`$1"+[Environment]::NewLine+">"+[Environment]::NewLine)
  }
  $src=Join-Path $tmp book.md
  [IO.File]::WriteAllText($src,($book -join ([Environment]::NewLine*2)))
  Copy-Item -LiteralPath (Join-Path $root 'fonts') -Destination $tmp.FullName -Recurse
  $head=Join-Path $tmp header.tex
  @'
\usepackage{lua-widow-control}
\usepackage{microtype}
\usepackage{etoolbox}
\AtBeginEnvironment{longtable}{\tablefont\setlength{\tabcolsep}{2.5pt}}
\setlength{\emergencystretch}{3em}
\raggedbottom
'@ | Set-Content -LiteralPath $head -Encoding Ascii
  # The source artwork stacks two logos. Only the lower panel is black on white.
  Add-Type -AssemblyName System.Drawing
  $art=[Drawing.Bitmap]::FromFile((Join-Path $root 'working\Phasmonic-Conversion-logo-01.png'))
  try {
    $panel=$art.Clone([Drawing.Rectangle]::new(0,701,1254,553),$art.PixelFormat)
    try {$panel.Save((Join-Path $tmp 'phasmonic-logo.png'),[Drawing.Imaging.ImageFormat]::Png)}
    finally {$panel.Dispose()}
  } finally {$art.Dispose()}
  $today=Get-Date
  $date=$today.ToString('MMMM d, yyyy',[Globalization.CultureInfo]::InvariantCulture)
  @"
\newcommand{\PhasRevision}{r$revision}
\newcommand{\PhasBuildDate}{$date}
"@ | Add-Content -LiteralPath $head -Encoding Ascii
  $titlePage=Join-Path $root 'title-page.tex'
  $opts=@(
    $src,'--from=markdown+raw_tex-smart','--standalone','--toc','--toc-depth=2',
    '--top-level-division=chapter','-V','documentclass=report','-V','papersize=letter',
    '-V','geometry:margin=0.65in','-V','fontsize=12pt',
    '-H',(Join-Path $root 'book-type.tex'),
    '-M','title=The Phasmonic Conversion','-V','date= ',
    '-H',$head,'-H',$titlePage,'-H',(Join-Path $root 'book-layout.tex'),
    '--lua-filter',(Join-Path $root 'book-layout.lua')
  )
  Push-Location $tmp.FullName
  try {
    if($check){
      & pandoc.exe @opts -o book.tex
      if($LASTEXITCODE){throw 'Pandoc check failed.'}
      $tex=[IO.File]::ReadAllText((Join-Path $tmp book.tex))
      foreach($key in '\chapter{','\clearpage','\begin{longtable}','\begin{tabular}','\begin{multicols}','\usepackage{lua-widow-control}','[['){
        Write-Host $key ([regex]::Matches($tex,[regex]::Escape($key))).Count
      }
      if(([regex]::Matches($tex,'\\chapter\{')).Count -ne $chapterIds.Count){throw "Expected $($chapterIds.Count) chapter headings."}
      $columns=$false
      foreach($line in ($tex -split '\r?\n')){
        if($line.StartsWith('\begin{multicols}')){
          if($columns){throw 'Nested columns in book layout.'}
          $columns=$true
        } elseif($line.StartsWith('\end{multicols}')){
          if(!$columns){throw 'Unmatched end of columns.'}
          $columns=$false
        } elseif($columns -and $line -match '^\\(chapter\{|section\{|subsection\{|clearpage|begin\{longtable\})'){
          throw "Full-width element inside columns: $line"
        }
      }
      if($columns -or !$tex.Contains('\begin{multicols}{2}')){throw 'Missing or unclosed columns.'}
      Write-Host 'LaTeX source checked. No PDF generated.'
    } else {
      if(!(Get-Command lualatex.exe -ErrorAction SilentlyContinue)){throw 'Install MiKTeX first: winget install -e --id MiKTeX.MiKTeX'}
      Write-Host 'Building PDF. Allow MiKTeX to install missing packages if prompted.'
      & pandoc.exe @opts --pdf-engine=lualatex -o book.pdf
      if($LASTEXITCODE -or !(Test-Path book.pdf)){throw 'PDF build failed.'}
      Copy-Item -LiteralPath .\book.pdf -Destination $out -Force
      Write-Host "Created $out"
    }
  } finally {Pop-Location}
} finally {Remove-Item -LiteralPath $tmp.FullName -Recurse -Force}
