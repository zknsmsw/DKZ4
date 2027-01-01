local segment = require "bj_dkz4_track"

return function(length, sleeper)
  local model = segment(length, sleeper)
  -- Include the recessed joint sleeves in the visual bounds only.
  local half = length / 2 + .121 + .03*length
  model.boundingInfo = {bbMin = {-half,-2.36,0}, bbMax = {half,2.36,5.42}}
  local stem = sleeper and "sleeper" or (length .. "m")
  for i, lod in ipairs(model.lods) do
    local function append(part, material)
      table.insert(lod.node.children, {
        name = part, transf = lod.node.transf, materials = {material},
        mesh = "railroad/bj_dkz4/tunnel/" .. stem .. "_" .. part .. "_lod" .. (i-1) .. ".msh"
      })
    end
    append("lining", "track/bj_dkz4/lining.mtl")
    if i < 3 then append("lights", "station/rail/bj_dkz4/lights.mtl") end
  end
  return model
end
