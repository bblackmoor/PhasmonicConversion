-- The report class starts each chapter on a new page. Balance the
-- columns before every section, wide table and explicit page break.
local function tex(s) return pandoc.RawBlock('latex', s) end

-- Markdown separator lengths are poor width estimates (e.g. Cost / Ability).
-- Reserve space for words, then share the rest by typical cell length.
local function layout(t)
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
  local narrow = n <= 3 and total <= 40 and #rows <= 14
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
  local height = narrow and size(46)
  if height and height <= 17 then
    -- longtable takes over the output routine and cannot run in multicols.
    -- Retain Pandoc's cell formatting in an indivisible tabular instead.
    local s = pandoc.write(pandoc.Pandoc({t}), 'latex')
    s = s:gsub('\\begin{longtable}%[%]', '\\begin{tabular}[b]')
         :gsub('\\endhead.-\\endlastfoot','')
         :gsub('\\end{longtable}', '\\bottomrule\\end{tabular}%%')
    assert(s:find('\\begin{tabular}',1,true) and not s:find('longtable'),
           'Unexpected Pandoc table format')
    return tex('\\par\\smallskip\\noindent{\\small\\setlength{\\tabcolsep}{3pt}' ..
               s .. '}\\par\\smallskip'), height
  end
  size(98)
  return t
end

function Pandoc(doc)
  local out, columns = pandoc.List(), false
  local start, reserve, samples
  local function switch(on)
    if columns == on then return end
    out:insert(tex(on and '\\begin{multicols}{2}' or '\\end{multicols}'))
    start, reserve = #out, 0
    columns = on
  end
  for _,block in ipairs(doc.blocks) do
    local heading = block.t == 'Header' and block.level <= 3
    local page = block.t == 'RawBlock' and block.text:match('^\\clearpage')
    local wide, height = heading or page, nil
    if block.t == 'Table' then
      block, height = layout(block)
      wide = block.t == 'Table'
    elseif block.t == 'BlockQuote' or block.t == 'Div' or
           block.t == 'BulletList' or block.t == 'OrderedList' then
      block = block:walk{Table=function(t) wide=true; return t end}
    end
    switch(not wide)
    -- Avoid starting a column pair in less space than a boxed table needs.
    if height and height > reserve then
      reserve = height
      if start > 2 and out[start-1].t == "Header" and out[start-1].level > 1 then
        out[start-2] = tex("\\sectionroom[" .. (height+8) .. "]")
      end
      out[start] = tex("\\begin{multicols}{2}[][" .. (height+3) .. "\\baselineskip]")
    end
    -- Character sheets have several adjacent tables. Keep the point
    -- summary with the sheet by reducing space around these tables.
    if heading and block.level == 1 then
      if samples then out:insert(tex('\\endgroup')) end
      samples = block.identifier == 'sample-characters'
      if samples then
        out:insert(tex('\\begingroup\\setlength{\\LTpre}{4pt}\\setlength{\\LTpost}{4pt}'))
      end
    end
    if heading and block.level > 1 then out:insert(tex('\\sectionroom')) end
    out:insert(block)
  end
  switch(false)
  if samples then out:insert(tex('\\endgroup')) end
  doc.blocks = out
  return doc
end
