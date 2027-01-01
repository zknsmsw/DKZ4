local path = "station/rail/bj_dkz4/"
local identity = {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1}

local function passengerNetwork(cfg)
  local inside, outside, terminals = {}, {}, {}
  local function edge(nodes, a, b, width)
    local t = {b[1]-a[1], b[2]-a[2], b[3]-a[3]}
    local id = #nodes
    nodes[id+1] = {a, t, width}
    nodes[id+2] = {b, t, width}
    return id
  end
  local top = cfg.trackZ + 0.53 + 1.08
  local junction = cfg.junction
  for index, side in ipairs({-1, 1}) do
    local terminal = {order = index-1, personEdges = {}, personNodes = {}}
    terminals[index] = terminal
    local function platform(x)
      return {x, side*cfg.waitY, top}
    end
    -- Match the stock double platform: the train is on the left of each
    -- directed waiting edge. Keep edge IDs and alighting positions stable.
    local reverse = cfg.trackY and side*(cfg.trackY-cfg.waitY) < 0
    local startIndex = reverse and 1 or 0
    local previous = -58
    for _, x in ipairs(cfg.stops or {-48,-36,-junction,-12,0,12,junction,36,48,58}) do
      local a, b = platform(previous), platform(x)
      if reverse then a, b = b, a end
      local first = edge(inside, a, b, 1.7)
      table.insert(terminal.personEdges, math.floor(first/2))
      table.insert(terminal.personNodes, first+startIndex)
      previous = x
    end
    table.insert(terminal.personNodes, #inside-1-startIndex)
  end
  cfg.access(edge, inside, outside, top, cfg)
  return {
    laneLists = {
      {linkable = false, nodes = inside, speedLimit = 20, transportModes = {"PERSON"}},
      {linkable = true, nodes = outside, speedLimit = 20, transportModes = {"PERSON"}}
    },
    terminals = terminals, runways = {}
  }
end

local function stationSigns(cfg)
  local labels = {}
  local function board(x, y, z, normal, w, h)
    table.insert(labels, {
      childId = "RootNode", type = "STATION_NAME", color = {1,1,1},
      fitting = "SCALE", alignment = "CENTER", verticalAlignment = "CENTER",
      renderMode = "EMISSIVE", alphaMode = "CUTOUT", nLines = 1,
      size = {w, h},
      transf = {-normal,0,0,0, 0,0,1,0, 0,normal,0,0, x+normal*w/2,y,z-h/2,1}
    })
  end
  for _, s in ipairs({-1, 1}) do
    cfg.signs(board, s)
    for _, x in ipairs(cfg.boards or {-48,-30,0,30,48}) do
      for _, n in ipairs({-1, 1}) do
        board(x, s*cfg.signY+n*.09, cfg.trackZ+4.52, n, 4.26, .48)
      end
    end
  end
  return {labels = labels}
end

return function(cfg)
  local network = passengerNetwork(cfg)
  local lods = {}
  local distance = {0, 150, 480, 2400}
  for i = 1, 3 do
    local children = {}
    local function append(prefix, transform, suffix, parts)
      for _, part in ipairs(parts or {"structure", "glass", "lights"}) do
        table.insert(children, {
          name = part .. suffix, transf = transform, materials = {path .. part .. ".mtl"},
          mesh = path .. prefix .. part .. "_lod" .. (i-1) .. ".msh"
        })
      end
    end
    if cfg.drop then
      -- Only the underground box follows the tracks. Keep the original headhouses at street level.
      append(cfg.prefix, {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,-cfg.drop,1}, "")
      append(cfg.prefix .. "entry_", identity, "_entry")
      for j, layer in ipairs(cfg.stairLayers) do
        append(layer.prefix, layer.transf, "_step" .. j, {"structure","lights"})
      end
    else
      append(cfg.prefix, identity, "")
    end
    lods[i] = {
      node = {name = "RootNode", transf = identity, children = children},
      static = false, visibleFrom = distance[i], visibleTo = distance[i+1]
    }
  end
  return {
    version = 1, lods = lods,
    boundingInfo = {bbMin = cfg.lo, bbMax = cfg.hi},
    collider = {type = "BOX", params = {halfExtents = {59.95,cfg.halfWidth,cfg.halfHeight}},
                transf = {1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,cfg.centreZ or cfg.halfHeight,1}},
    metadata = {transportNetworkProvider = network, labelList = stationSigns(cfg)}
  }
end
