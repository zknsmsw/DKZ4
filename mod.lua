function data()
return {
  info = {
    minorVersion = 2,
    severityAdd = "NONE",
    severityRemove = "CRITICAL",
    name = "北京地铁 1 号线 DKZ4G · S410",
    description = "DKZ4G 六节编组，最高速度 80 km/h。附北京地铁第三轨，铺轨时请开启电气化。",
    tags = { "Vehicle", "Train", "Multiple Unit", "Track", "Asia" },
    authors = { { name = "S410 Project", role = "CREATOR" } }
  },
  postRunFn = function()
    -- Keep the electrified station module. Both variants look identical.
    local modules = api.res.moduleRep
    for i, name in ipairs(modules.getAll()) do
      if name == "trainstation_bj_dkz4_third_rail.lua" then
        modules.setVisible(i - 1, false)
        break
      end
    end
  end
}
end
