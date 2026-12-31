function data()
return {
  info = {
    minorVersion = 3,
    severityAdd = "NONE",
    severityRemove = "CRITICAL",
    name = "北京地铁 1 号线 DKZ4G · S410",
    description = "DKZ4G 六节编组，最高速度 80 km/h。附北京地铁第三轨，铺轨时请开启电气化。",
    tags = { "Vehicle", "Train", "Multiple Unit", "Track", "Asia" },
    authors = { { name = "S410 Project", role = "CREATOR" } }
  },
  postRunFn = function()
    -- Only the original powered variant belongs in the station menu.
    local hidden = {
      ["trainstation_bj_dkz4_third_rail.lua"] = true,
      ["trainstation_bj_dkz4_third_rail_gap.lua"] = true,
      ["trainstation_bj_dkz4_third_rail_gap.luacatenary"] = true,
    }
    local modules = api.res.moduleRep
    for i, name in ipairs(modules.getAll()) do
      if hidden[name] then
        modules.setVisible(i - 1, false)
      end
    end
  end
}
end
