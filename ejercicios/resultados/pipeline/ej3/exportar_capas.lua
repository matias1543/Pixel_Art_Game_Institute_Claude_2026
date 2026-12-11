-- Ejercicio 3 (Pipeline): exporta cada capa visible del frame actual como PNG separado.
-- Uso: File > Scripts > Open Scripts Folder, copiar este archivo, y luego File > Scripts > exportar_capas
local spr = app.activeSprite
if not spr then return app.alert("Abrí un sprite primero") end
if spr.filename == "" or not app.fs.isFile(spr.filename) then
  return app.alert("Guardá el archivo antes de exportar")
end

local carpeta = app.fs.joinPath(app.fs.filePath(spr.filename), app.fs.fileTitle(spr.filename) .. "_capas")
app.fs.makeDirectory(carpeta)

local frame = app.activeFrame.frameNumber
local exportadas = 0

for _, capa in ipairs(spr.layers) do
  if capa.isVisible and capa.isImage then
    local cel = capa:cel(frame)
    if cel then
      -- Imagen del tamaño del lienzo con la capa en su posición
      local img = Image(spr.width, spr.height, spr.colorMode)
      img:drawImage(cel.image, cel.position)
      local nombre = capa.name:lower():gsub("%s+", "_"):gsub("[^%w_%-]", "")
      img:saveAs{ filename = app.fs.joinPath(carpeta, nombre .. ".png"), palette = spr.palettes[1] }
      exportadas = exportadas + 1
    end
  end
end

app.alert("Capas exportadas: " .. exportadas .. "\n" .. carpeta)
