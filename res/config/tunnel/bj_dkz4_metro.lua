function data()
  local dir = "railroad/bj_dkz4/portal/"
  return {
    name = "北京地铁隧道",
    carriers = {"RAIL"}, yearFrom = 1969, yearTo = 0,
    portals = {
      {dir .. "single.mdl"},
      {dir .. "double.mdl"},
      {dir .. "left.mdl", dir .. "middle.mdl", dir .. "right.mdl"}
    },
    cost = 600
  }
end
