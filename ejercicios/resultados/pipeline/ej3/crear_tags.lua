-- Ejercicio 3 (Pipeline): crea un archivo de personaje con los frames y tags estándar.
local animaciones = {
  { nombre = "idle",      frames = 4, ms = 150 },
  { nombre = "walk",      frames = 8, ms = 100 },
  { nombre = "run",       frames = 6, ms = 80  },
  { nombre = "jump_up",   frames = 1, ms = 100 },
  { nombre = "jump_fall", frames = 1, ms = 100 },
  { nombre = "land",      frames = 2, ms = 80  },
  { nombre = "attack",    frames = 6, ms = 70  },
  { nombre = "hurt",      frames = 2, ms = 100 },
  { nombre = "death",     frames = 8, ms = 100 },
}

local d = Dialog("Nuevo personaje")
d:number{ id = "w", label = "Ancho", text = "32", decimals = 0 }
d:number{ id = "h", label = "Alto",  text = "32", decimals = 0 }
d:button{ id = "ok", text = "Crear" }
d:show()
if not d.data.ok then return end

local spr = Sprite(d.data.w, d.data.h, ColorMode.RGB)
spr.layers[1].name = "personaje"
local fx = spr:newLayer()
fx.name = "efectos"

local total = 0
for _, a in ipairs(animaciones) do total = total + a.frames end
for _ = 2, total do spr:newEmptyFrame() end

local inicio = 1
app.transaction(function()
  for _, a in ipairs(animaciones) do
    local fin = inicio + a.frames - 1
    local tag = spr:newTag(inicio, fin)
    tag.name = a.nombre
    for i = inicio, fin do spr.frames[i].duration = a.ms / 1000 end
    inicio = fin + 1
  end
end)

app.alert("Creado con " .. total .. " frames y " .. #animaciones .. " tags")
