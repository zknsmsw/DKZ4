-- Bottom landing to street. The top landing and final apron are the only
-- linkable nodes, preventing shortcuts to roads or tunnels below the station.
return function(edge, inside, outside, x, side, island, cfg)
  local y = island and 15 or 13
  local z = island and -7 or -8.39
  local run, landing, flights = 6, 1.5, 2
  if not island then run, landing, flights = 5.1, 1.4, 3 end
  local function point(d, h)
    return {x,side*d,h}
  end
  local p = point(y,z-cfg.drop)
  -- Each return stair climbs five metres. Local axes rotate together at the
  -- opposite entrance, keeping the walking line on the same treads.
  if cfg.drop > 0 then
    local function layer(prefix,h)
      table.insert(cfg.stairLayers, {
        prefix = prefix,
        transf = {side,0,0,0, 0,side,0,0, 0,0,1,0, x,side*y,h,1}
      })
    end
    local function walk(dx,dy,h)
      local q = {x+side*dx,side*(y+dy),h}
      edge(inside,p,q,2)
      p = q
    end
    for i = cfg.drop/5, 1, -1 do
      local h = z-i*5
      layer("return_",h)
      if i == cfg.drop/5 then
        walk(0,1.5,h)
      else
        walk(4,1.5,h)
      end
      walk(7,1.5,h)
      walk(7,3,h)
      walk(7,7.5,h+2.5)
      walk(7,9,h+2.5)
      walk(4,9,h+2.5)
      walk(4,7.5,h+2.5)
      walk(4,3,h+5)
    end
    layer("return_top_",z)
    walk(4,-1.4,z)
    walk(0,-1.4,z)
    walk(0,0,z)
  end
  local function step(nodes, d, h)
    local q = point(d,h)
    edge(nodes,p,q,2.3)
    p = q
  end
  for i = 1, flights do
    local h = z+(.12-z)*i/flights
    local d = y+(run+landing)*i-landing
    step(inside,d,h)
    if i < flights then step(inside,d+landing,h) end
  end
  local lip = island and 28.5 or 31.1
  step(inside,lip+2.5,.12)
  step(outside,lip+4,0)
end
