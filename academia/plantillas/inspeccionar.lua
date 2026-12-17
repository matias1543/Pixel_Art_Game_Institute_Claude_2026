-- Taller PA14. Solo lectura. Las medidas esperadas se pueden editar.
local ancho, alto = 24, 24
local s = app.sprite or app.activeSprite
if not s then
  app.alert("Abrí un sprite antes de ejecutar la inspección.")
  return
end
local total, detalle = 0, {}
for i, cuadro in ipairs(s.frames) do
  local ms = math.floor(cuadro.duration * 1000 + 0.5)
  total = total + ms
  if i <= 12 then detalle[#detalle+1] = tostring(ms) end
end
local ok = (s.width == ancho and s.height == alto)
local texto = {
  string.format("Celda de %d x %d px. %d cuadros.",s.width,s.height,#s.frames),
  string.format("Tira horizontal sin recortar de %d x %d px.",s.width*#s.frames,s.height),
  string.format("Duración total de %d ms.",total),
  "Tiempos en ms (hasta 12 cuadros)  " .. table.concat(detalle, ", "),
  (ok and "Coincide con la celda prevista." or string.format("Revisá la medida prevista de %d x %d.",ancho,alto))
}
app.alert { title="Correo nocturno / Inspección", text=texto }
