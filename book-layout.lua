-- The report class starts each chapter on a new page. Balance the
-- columns before every section, wide table and explicit page break.
local function tex(s) return pandoc.RawBlock('latex', s) end

-- Markdown separator lengths are poor width estimates (e.g. Cost / Ability).
-- Reserve space for words, then share the rest by typical cell length.
local function layout(t, sheet)
  local n = #t.colspecs
  local rows, peak, word, sum = {}, {}, {}, {}
  local function collect(list)
    for _,r in ipairs(list) do
      local lengths = {}
      for i,c in ipairs(r.cells) do
        local s = pandoc.utils.stringify(c)
        local len = utf8.len(s)
        lengths[i] = len
        peak[i] = math.max(peak[i] or 0, len)
        sum[i] = (sum[i] or 0) + len
        word[i] = word[i] or 4
        for w in s:gmatch('[^ \t\n]+') do
          word[i] = math.max(word[i], (utf8.len(w)))
        end
      end
      rows[#rows+1] = lengths
    end
  end
  collect(t.head.rows)
  for _,b in ipairs(t.bodies) do collect(b.head); collect(b.body) end
  collect(t.foot.rows)
  local base, weight, total, demand = {}, {}, 0, 0
  for i=1,n do
    base[i] = math.min(word[i]+1, 18)
    weight[i] = math.sqrt(peak[i] * sum[i] / #rows) + 1
    total = total + base[i]
    demand = demand + weight[i]
  end
  local narrow = not sheet and n <= 3 and total <= 40 and #rows <= 14
  local function size(chars)
    local specs = t.colspecs
    for i=1,n do
      local extra = math.max(0, chars-total) * weight[i]/demand
      specs[i][2] = 0.992 * (base[i]+extra)/math.max(chars,total)
    end
    t.colspecs = specs
    local lines = 0
    for _,r in ipairs(rows) do
      local height = 1
      for i,len in ipairs(r) do
        height = math.max(height, math.ceil(len/(chars*specs[i][2]*0.88)))
      end
      lines = lines + height
    end
    return lines
  end
  local height = narrow and size(42)
  if height and height <= 17 then
    -- longtable takes over the output routine and cannot run in multicols.
    -- Retain Pandoc's cell formatting in an indivisible tabular instead.
    local s = pandoc.write(pandoc.Pandoc({t}), 'latex')
    s = s:gsub('\\begin{longtable}%[%]', '\\begin{tabular}[b]')
         :gsub('\\endhead.-\\endlastfoot','')
         :gsub('\\end{longtable}', '\\bottomrule\\end{tabular}%%')
    assert(s:find('\\begin{tabular}',1,true) and not s:find('longtable'),
           'Unexpected Pandoc table format')
    return tex('\\par\\smallskip\\noindent{\\tablefont\\setlength{\\tabcolsep}{3pt}' ..
               s .. '}\\par\\smallskip'), height
  end
  size(90)
  if not sheet and n >= 9 and t.head.rows[1] and
     pandoc.utils.stringify(t.head.rows[1].cells[n]) == 'Notes' and peak[n] >= 35 then
    local specs = t.colspecs
    local old = specs[n][2]
    local target = math.min(0.13, old + 0.045)
    if target > old then
      local scale = (0.992-target)/(0.992-old)
      for i=1,n-1 do specs[i][2] = specs[i][2] * scale end
      specs[n][2] = target
      t.colspecs = specs
    end
  end
  return t
end

function Pandoc(doc)
  -- Strip Obsidian callout syntax while retaining its title and content.
  doc = doc:walk{Para=function(p)
    local c = p.content
    if c[1] and c[1].t == 'Str' and c[1].text:match('^%[!conversion%]%-?$') then
      c:remove(1)
      if c[1] and c[1].t == 'Space' then c:remove(1) end
      if c[1] and c[1].t == 'Str' and c[1].text == 'Source-System' and c[3] and c[3].t == 'Str' and c[3].text == 'Note' then
        c:remove(1); c:remove(1); c:remove(1)
        c:insert(1,pandoc.Strong({pandoc.Str('Source-System'),pandoc.Space(),pandoc.Str('Note')}))
      end
      return p
    end
  end}
  doc = doc:walk{Table=function(t)
    for _,row in ipairs(t.head.rows) do
      for _,cell in ipairs(row.cells) do
        for _,b in ipairs(cell.contents) do
          if b.t == 'Plain' or b.t == 'Para' then
            b.content = {pandoc.Strong(b.content)}
          end
        end
      end
    end
    return t
  end}
  local out, columns = pandoc.List(), false
  local start, reserve, samples, intro, animals
  local function switch(on)
    if columns == on then return end
    out:insert(tex(on and '\\begin{multicols}{2}' or '\\end{multicols}'))
    start, reserve = #out, 0
    columns = on
  end
  for i,block in ipairs(doc.blocks) do
    local following = doc.blocks[i+1]
    local beforeTable = block.t == "Header" and following and following.t == "Table"
    local heading = block.t == 'Header' and block.level <= 3
    local page = block.t == 'RawBlock' and block.text:match('^\\clearpage')
    local wide, height = heading or page or beforeTable, nil
    if block.t == 'Table' then
      block, height = layout(block, samples)
      wide = block.t == 'Table'
    elseif block.t == 'BlockQuote' or block.t == 'Div' or
           block.t == 'BulletList' or block.t == 'OrderedList' then
      block = block:walk{Table=function(t) wide=true; return t end}
    end
    switch(not wide and not samples)
    -- Avoid starting a column pair in less space than a boxed table needs.
    if height and height > reserve then
      reserve = height
      if start > 3 and out[start-2].t == "Header" and out[start-2].level > 1 and out[start-2].level <= 3 then
        out[start-3] = tex("\\sectionroom[" .. (height+5) .. "]")
      end
      out[start] = tex("\\begin{multicols}{2}[][" .. (height+1) .. "\\baselineskip]")
    end
    -- Character sheets have several adjacent tables. Keep the point
    -- summary with the sheet by reducing space around these tables.
    if heading and block.level == 1 then
      if samples or intro then out:insert(tex('\\endgroup')) end
      samples = block.identifier == 'sample-characters'
      intro = block.identifier == 'introduction'
      if intro then out:insert(tex('\\begingroup\\setlength{\\LTpre}{1pt}\\setlength{\\LTpost}{1pt}\\setlength{\\multicolsep}{1pt}\\renewcommand{\\arraystretch}{0.85}\\setlength{\\parskip}{1pt}\\renewcommand{\\headrule}{\\par\\nobreak\\vskip 2pt{\\color{ruleink}\\hrule height .55pt}\\nobreak\\vskip 1pt}')) end
      if samples then
        out:insert(tex('\\begingroup\\fontsize{11}{13}\\selectfont\\renewcommand{\\tablefont}{\\Barlow\\fontsize{10.5}{12}\\selectfont}\\renewcommand{\\sectionstyle}{\\sheetname}\\setlength{\\LTpre}{1pt}\\setlength{\\LTpost}{1pt}\\setlength{\\multicolsep}{1pt}\\setlength{\\premulticols}{1\\baselineskip}\\renewcommand{\\arraystretch}{0.85}\\setlength{\\parskip}{1pt}'))
      end
    end
    if heading and block.identifier == 'animals-and-standard-npcs' then
      animals = true
      out:insert(tex('\\begingroup\\setlength{\\LTpre}{2pt}\\setlength{\\LTpost}{2pt}\\renewcommand{\\arraystretch}{0.90}\\setlength{\\multicolsep}{2pt}'))
    end
    -- Reserve room for adjacent headings, or the first rows of a table.
    if (heading or beforeTable) and block.level > 1 then
      local stacked = following and following.t == 'Header'
      local lines = intro and 3 or samples and (stacked and 7 or (beforeTable and 5 or 4)) or (stacked and 10 or (beforeTable and 8 or 5))
      out:insert(tex('\\sectionroom[' .. lines .. ']'))
    end
    -- These section transitions have a stacked heading/table that cannot
    -- fit in the remainder of their previous page after column balancing.
    if heading and (block.identifier == 'armor-and-shields' or block.identifier == 'automatons') then
      out:insert(tex('\\clearpage'))
    end
    out:insert(block)
    if beforeTable and not heading and not samples then
      -- LaTeX's run-in-to-table transition otherwise lets the table rule
      -- touch the heading's baseline when LTpre is small.
      out:insert(tex('\\par\\nobreak\\vskip 5pt\\nobreak'))
    end
    if heading and block.level > 1 then out:insert(tex('\\headrule')) end
  end
  switch(false)
  if animals then out:insert(tex('\\endgroup')) end
  if samples or intro then out:insert(tex('\\endgroup')) end
  doc.blocks = out
  return doc
end
