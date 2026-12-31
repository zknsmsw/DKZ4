local path = "vehicle/train/bj_dkz4_s410/"

-- Local +X points out of the display. S4106 is rotated by the multiple unit.
local function mount(x, z, direction)
  return { direction,0,0,0, 0,direction,0,0, 0,0,1,0, x,0,z,1 }
end

local function part(name, mesh, material, transf)
  return {
    name = name,
    mesh = path .. mesh .. ".msh",
    materials = {path .. material .. ".mtl"},
    transf = transf or mount(0, 0, 1)
  }
end

local function animation(name)
  return {type = "FILE_REF", params = {id = path .. name .. ".ani"}}
end

-- TF2 uses zero-based preorder IDs including the root and both bogie groups.
local function nodeCount(node)
  local count = 1
  for _, child in ipairs(node.children or {}) do
    count = count + nodeCount(child)
  end
  return count
end

local function cabLights(root, config)
  local first = nodeCount(root)
  -- Each visibility list needs a distinct node, even when the lens is shared.
  for i, key in ipairs({"frontForwardParts", "backForwardParts", "frontBackwardParts", "backBackwardParts"}) do
    local lens = (i == 1 or i == 3) and "halogen" or "tail_led"
    table.insert(root.children, part(key, lens, lens))
    config[key] = {first + i - 1}
  end
end

local function doorLights(root, cab, side)
  local light = part("door_outer_" .. side, "door_outer", "door_red")
  light.animations = {}
  for _, action in ipairs({"open", "close"}) do
    local id = action .. "_door_outer"
    light.animations[action .. "_doors_" .. side] = animation(id)
    light.animations[action .. "_all_doors"] = animation(id)
  end
  local x = cab and -0.345 or -0.455
  table.insert(root.children, {
    name = "door_outer_mount_" .. side,
    transf = mount(x, 0, side == "left" and 1 or -1),
    children = {light}
  })
end

local function label(labels, anchor, kind, left, width, height, replacement)
  local params = {}
  if replacement then
    params.expr = "^(.+)$"
    params.replace = replacement
  end
  table.insert(labels, {
    childId = anchor, type = kind, params = params,
    filter = replacement and "CUSTOM" or "NONE",
    renderMode = "EMISSIVE", alphaMode = "CUTOUT", alpha = 1,
    color = {1, 0.16, 0.055}, fitting = "SCALE", nLines = 1,
    alignment = "CENTER", verticalAlignment = "CENTER",
    size = {width, height},
    transf = {0,1,0,0, 0,0,1,0, 1,0,0,0, 0.002,left,-height/2,1}
  })
end

local function saloonScreen(root, labels, name, x, direction, destination)
  local board = part(name, "saloon_screen", "paint", mount(x, 3.123, direction))
  table.insert(root.children, board)
  if labels then
    label(labels, name, "NEXT_STOP", -0.364, 0.728, 0.104, "下一站，\\1")
  end
  if destination then
    -- A second opaque page moves just ahead of the next-stop page for 4 s
    -- out of every 10. Its label and its mask share the same animated mesh.
    local page = part(name .. "_terminal", "saloon_screen", "paint")
    page.animations = {forever = animation("destination")}
    table.insert(root.children, {
      name = name .. "_mount", transf = mount(x - direction*0.006, 3.123, direction),
      children = {page}
    })
    if labels then
      -- LINE_DESTINATION has no regex filter. Use the native label for the prefix.
      label(labels, page.name, "NEXT_STOP", -0.368, 0.408, 0.084, "本次列车终点站是")
      label(labels, page.name, "LINE_DESTINATION", 0.045, 0.323, 0.084)
    end
  end
end

return function(model, cab)
  local destination = commonapi and commonapi.supports and commonapi.supports("LINE_DESTINATION")
  local labels = {}
  model.metadata.labelList = {labels = labels}
  for i, lod in ipairs(model.lods) do
    local root = lod.node
    -- Every LOD contains the same named anchors. Metadata is shared across LODs.
    local addLabels = i == 1 and labels
    if cab then
      cabLights(root, model.metadata.railVehicle.configs[i])
      local screen = part("cab_screen", "cab_screen", "paint",
        {0.99325,0,0.116,0, 0,1,0,0, -0.116,0,0.99325,0, 9.2725,0.766,2.89245,1})
      table.insert(root.children, screen)
      if addLabels then
        label(labels, screen.name, destination and "LINE_DESTINATION" or "NEXT_STOP", -0.255, 0.51, 0.145)
      end
    end
    saloonScreen(root, addLabels, "rear_display", -9.174, 1, destination)
    saloonScreen(root, addLabels, "front_display", cab and 7.421 or 9.174, -1, destination)
    doorLights(root, cab, "left")
    doorLights(root, cab, "right")
  end
  return model
end
