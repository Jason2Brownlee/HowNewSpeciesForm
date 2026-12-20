-- One native figure with distinct alt text, caption and stable ID.
function Div(div)
  if not div.classes:includes('diagram') then return nil end
  local image = div.content[1].content[1]
  if image.t ~= 'Image' then error('Expected image in diagram ' .. div.identifier) end
  local caption = {long = {pandoc.Plain({pandoc.Str(div.attributes.caption)})}}
  return pandoc.Figure({pandoc.Plain({image})}, caption, pandoc.Attr(div.identifier))
end
