function data()
  -- The station mesh supplies the end walls for both separate and paired bores.
  local blank = "railroad/bj_dkz4/hidden_pole.mdl"
  return {
    name = "北京地铁 · 地下站台段",
    carriers = {"RAIL"}, yearFrom = -1, yearTo = -1,
    portals = {{blank}, {blank}, {blank, blank, blank}},
    cost = 600
  }
end
