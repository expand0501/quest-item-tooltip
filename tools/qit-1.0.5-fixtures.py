from pathlib import Path
from lupa.luajit20 import LuaRuntime
import re

src = Path("mods/quest-item-tooltip/src/gamedata/scripts")
active = Path("F:/GAMMA/mods")
ref = Path("reference/repos")
dogma = active / "DOGMA_Russian_by_Expand_0.6.5.2/gamedata/scripts"

def read(path):
    return path.read_bytes().decode("latin-1").replace("\r\n", "\n")

def method(source, signature):
    return re.search(r"^" + re.escape(signature) + r"[^\n]*\n.*?^end\b", source, re.S | re.M).group(0)

lua = LuaRuntime()
run = lua.execute
run(r"""
callbacks, events, options, task_info, values = {}, {}, {}, {}, {}
function RegisterScriptCallback(name, fn) callbacks[name] = fn end
function UnregisterScriptCallback(name, fn) if callbacks[name] == fn then callbacks[name] = nil end end
function CreateTimeEvent(id, name, delay, fn) assert(delay == 0); events[name] = fn end
function RemoveTimeEvent(id, name) events[name] = nil end
function tick()
  for k, fn in pairs(events) do assert(fn()); events[k] = nil end
end
local function pass(v) return v end
game = {translate_string = pass}
function alife() return nil end
function printf(...) end
local time = 0
function time_global() time = time+1; return time end
ini_sys = {section_exist = function() return true end}
ui_mcm = {get = function(path) return options[path] end}
ui_item = {
    item_description = function(obj, text) return text end,
    get_sec_desc = function(sec) return "BASE " .. sec end,
}
items = {}
db = { actor = {
    alive = function() return true end,
    get_task = function(self, key) return task_info[key] end,
    iterate_belt = function() end,
    iterate_inventory = function(self, fn) for _, item in ipairs(items) do fn(self, item) end end,
    object = function(self, sec) for _, item in ipairs(items) do if item:section() == sec then return item end end end,
}}
function item(sec, cond)
  return {section = function() return sec end, condition = function() return cond end}
end
function load_var(obj, key) return values[key] end
local ini = {fields = {}}
function ini:r_string_ex(t, k) return self.fields[t .. "/" .. k] end
function ini:line_exist(t, k) return self:r_string_ex(t,k) ~= nil end
task_manager = {
  task_ini = ini, get_task_manager = function() return {task_info = task_info} end,
}
function field(t,k,v) ini.fields[t.."/"..k] = v end
function task(t, status, sec, cond)
  for k in pairs(task_info) do task_info[k] = nil end
  task_info[t] = {stage = 0}
  field(t,"status_functor",status)
  values[t .. "_fetch"] = sec
  if callbacks.actor_on_task_callback then callbacks.actor_on_task_callback() end
  return task_info[t]
end
function has(str, token) assert(str:find(token,1,true), str .. " missing " .. token) end
function lacks(str, token) assert(not str:find(token,1,true), str .. " contains " .. token) end
""")
loadout = read(dogma / "zzzz_dogma_gui_weapon_tooltips_loadout.script")
run("local base_get_sec_desc\nlocal function build_sec_desc_header(sec) return 'DOGMA ' end\n" +
    method(loadout, "local function sec_desc_hook(") + "\n" +
    method(loadout, "local function install_desc_hooks(") + "\ndogma_install = install_desc_hooks")
run(read(src / "quest_item_tooltip.script"))
run(r"""
dogma_install() -- Real early DOGMA capture retains the base before QIT starts.
on_game_start()
local special = "esc_2_12_stalker_nimble_task_1"
task(special, "actor_has_fetch_item", "rifle")
items = {item("rifle",0.89)}
has(ui_item.get_sec_desc("rifle"), "DOGMA BASE rifle")
has(ui_item.get_sec_desc("rifle"), "st_qit_quest_weapon_cond")
dogma_install() -- DOGMA reclaims the outer hook.
lacks(ui_item.get_sec_desc("rifle"), "st_qit_header")
callbacks.actor_on_first_update()
tick()
has(ui_item.get_sec_desc("rifle"), "DOGMA BASE rifle")
has(ui_item.get_sec_desc("rifle"), "st_qit_header")
local captured = ui_item.get_sec_desc
ui_item.get_sec_desc = function(sec) return "OTHER " .. captured(sec) end
callbacks.actor_on_first_update()
tick()
local wrapped = ui_item.get_sec_desc("rifle")
local _, count = wrapped:gsub("st_qit_header","")
assert(count == 1 and wrapped:find("OTHER DOGMA BASE",1,true), wrapped)
dogma_install()
callbacks.actor_on_first_update()
callbacks.actor_on_net_destroy()
assert(next(events) == nil)
callbacks.on_game_load()
callbacks.actor_on_first_update()
tick()
has(ui_item.get_sec_desc("rifle"), "st_qit_header")
has(ui_item.item_description(items[1], "OBJECT"), "st_qit_header")
options["quest_item_tooltip/enabled"] = false
callbacks.on_option_change()
lacks(ui_item.get_sec_desc("rifle"), "st_qit_header")
lacks(ui_item.item_description(items[1], "OBJECT"), "st_qit_header")
options["quest_item_tooltip/enabled"] = true
callbacks.on_option_change()

task("multi_fixture", "multifetch_status_functor")
field("multi_fixture","required_item_1","filter")
field("multi_fixture","required_item_1_num","2")
field("multi_fixture","required_item_1_cond","0.75")
items = {item("filter",0.74),item("filter",0.75),item("filter",0.76)}
local line = ui_item.get_sec_desc("filter")
has(line, "st_qit_cond_above 75%")
has(line, "%c[255,255,255,0]1")
items = {item("filter",0.75)}
has(ui_item.get_sec_desc("filter"), "%c[255,204,0,51]0")
items = {item("filter",0.751),item("filter",0.76)}
has(ui_item.get_sec_desc("filter"), "%c[255,51,255,102]2")

local warfare = task("warfare_fixture","actor_has_fetch_weapon_warfare","rifle")
warfare.stage = 1
items = {item("rifle",0.599),item("rifle",0.60)}
line = ui_item.get_sec_desc("rifle")
has(line, "st_qit_cond 60%")
has(line, "%c[255,51,255,102]1")
""")
lua.globals().task_status_functor = lua.table()
relative_fetch = "G.A.M.M.A/modpack_addons/463- Tasks QoL Pack - Serious/gamedata/scripts/tasks_fetch.script"
for branch in ("gamma-main", "gamma-dev2"):
    fetch = read(ref / branch / relative_fetch)
    if branch == "gamma-dev2":
        run(method(fetch, "function has_bad_part("))
    run(method(fetch, "task_status_functor.actor_has_fetch_item = function("))
    run(r"""
    part_condition = 1
    item_parts = {get_parts_con = function() return {part_condition} end}
    """)
    for tid in ("esc_2_12_stalker_nimble_task_1", "jup_b220_trapper_task_3"):
        for c, part, ready in (
            ((0.89, 1, False), (0.95, 1, True)) if branch == "gamma-main" else
            ((0.8, 1, False), (0.95, 0.4, False), (0.89, 1, True))
        ):
            lua.globals().task_key, lua.globals().c, lua.globals().part, lua.globals().ready = tid, c, part, ready
            run(r"""
            local t = task(task_key,"actor_has_fetch_item","rifle")
            items = {item("rifle", c)}
            part_condition = part
            task_status_functor.actor_has_fetch_item(t,task_key)
            assert((t.stage == 1) == ready)
            local line = ui_item.get_sec_desc("rifle")
            has(line, "st_qit_quest_weapon_cond")
            has(line, ready and "%c[255,51,255,102]1" or "%c[255,255,255,0]1")
            """)
print("PASS section hook reclaim, callback order, same-object MCM, multifetch cutoff, warfare cutoff, main/dev2 weapon stage")

lua = LuaRuntime()
run = lua.execute
run(r"""
local widget_mt = {}
widget_mt.__index = widget_mt
function widget_mt:GetWndPos() return {x=self.x,y=self.y} end
function widget_mt:GetWidth() return self.w end
function widget_mt:GetHeight() return self.h end
function widget_mt:IsShown() return self.visible end
function widget_mt:Show(v) self.visible = v end
function widget_mt:SetWndSize(v) self.w,self.h = v.x,v.y end
function widget_mt:SetWndPos(v) self.x,self.y=v.x,v.y; self.moves=(self.moves or 0)+1 end
function widget_mt:SetTextAlignment() end
function widget_mt:SetTextComplexMode() end
function widget_mt:GetText() return "" end
function widget_mt:SetText() end
function widget_mt:AdjustHeightToText() self.h=14 end
function widget(x,y,w,h)
  return setmetatable({x=x,y=y,w=w,h=h,visible=true},widget_mt)
end
function vector2()
  return {set=function(self,x,y) self.x,self.y=x,y; return self end}
end
utils_xml = {sync_size=function(a,b) b:SetWndSize(vector2():set(a.w,a.h)) end}
function printf() end
craft_on = true
ui_mcm = {get=function(key)
  if key == "quest_item_tooltip/fix_craft_layout" then return craft_on end
  return false
end}
cb = {}
function RegisterScriptCallback(k,f) cb[k]=f end
function UnregisterScriptCallback(k,f) assert(cb[k]==f); cb[k]=nil end
UIInfoItem = {}
utils_ui = {UIInfoItem=UIInfoItem}
local cls = UIInfoItem
function cls:Update() end
function cls:Show(v) self.dialog:Show(v) end
function cls:MoveRecipesRightVertical() self.stock_moved = true end
function cls:SyncRecipesText(vertical, name)
  self[name .. "_txt"]:SetWndPos(vector2():set(20,self[name].y))
end
function cls:Sync_Finale(cond, after, box, frame, pad)
  if cond then
    if after then self:Sync_Y(after,box,pad) end
    self:Sync_H(box,frame,pad)
    self:Show(true)
    return true
  end
end
local cc_mt={}
cc_mt.__index=cc_mt
function cc_mt:SetGridSpecs() end
function cc_mt:Reinit(tbl) self.n=#tbl; self.refills=(self.refills or 0)+1 end
function cc_mt:AdjustHeightToCell()
  self.prof.h = 35 * math.ceil(self.n/math.max(1,math.floor(self.prof.w/40)))
end
function cls:AddRecipesContainer(_,tbl,name)
  local cc=setmetatable({prof=widget(0,30,440,35),scroll=widget(0,30,440,35)},cc_mt)
  cc:Reinit(tbl)
  cc:AdjustHeightToCell()
  self.CC[name]=cc
  self[name]=widget(20,0,cc.prof.w,1)
  self[name]:SetWndSize(vector2():set(cc.prof.w,cc.prof.h+30))
  self[name]:Show(true)
  self[name.."_txt"]:Show(true)
end
function cls:RemoveRecipesContainer(name)
  self.CC[name]=nil
  self[name]:Show(false)
  self[name.."_txt"]:Show(false)
end
function fixture(amount,width)
  local o=setmetatable({}, {__index=cls})
  o.frame=widget(0,0,width or 500,1)
  o.dialog=widget(0,0,width or 500,1)
  o.desc=widget(20,70,(width or 500)-40,80)
  o.stats_dialog=widget(20,160,180,amount)
  o.stats={{base=widget(0,0,160,18),cap=widget(0,0,160,18)}}
  o.CC={}
  o.recipes=widget(20,0,460,1); o.cooking=widget(20,0,460,1)
  o.recipes_txt=widget(20,0,440,14); o.cooking_txt=widget(20,0,440,14)
  o:RemoveRecipesContainer("recipes"); o:RemoveRecipesContainer("cooking")
  return o
end
function populate(o,name,n,before)
  local t={}
  for i=1,n do t[i]=i end
  o:AddRecipesContainer(30,t,name)
  o:Sync_Finale(true,before,o[name],o.frame,10)
  o:SyncRecipesText(false,name)
end
function inside(o,name)
  local box,cap,cc=o[name],o[name.."_txt"],o.CC[name]
  assert(cap.y+cap.h <= box.y+cc.prof.y, name .. " caption overlap")
  assert(box.y+cc.prof.y+cc.prof.h <= o.frame.h, name .. " clipped height")
  assert(box.x+box.w <= o.frame.w, name .. " clipped width")
end
""")
hd = read(active / "HD Inventory Framework UI Patch GAMMA/gamedata/scripts/utils_ui.script")
run(method(hd, "function UIInfoItem:Sync_Y(") + "\n" + method(hd, "function UIInfoItem:Sync_H("))
host = read(dogma / "zzzz_dogma_gui_weapon_tooltips_main.script")
run(r"""
F={}
local function reset_box_width() end
local function apply_compact_header() end
local function pick_header_tail(info) return info.desc end
local function sync_parts_layout(info,tail) return tail,0 end
local function fit_dialog_to_frame(info) info.dialog.h=info.frame.h end
local SECTION_GAP, BOTTOM_OFFSET, PANEL_TOP_OFFSET = 10,10,0
""" + method(host, "local function place_below(") + "\n" + method(host, "function F.layout_stack("))
run(read(src / "quest_item_tooltip_craft_layout.script"))
run(r"""
on_game_start()
cb.actor_on_first_update()
local short=fixture(120)
populate(short,"recipes",2,short.stats_dialog)
populate(short,"cooking",2,short.recipes)
F.layout_stack(short)
local moves=short.recipes_txt.moves+short.cooking_txt.moves
for i=1,10 do F.layout_stack(short) end
assert(moves==short.recipes_txt.moves+short.cooking_txt.moves)
inside(short,"recipes"); inside(short,"cooking")

local tall=fixture(480)
populate(tall,"recipes",18,tall.stats_dialog)
populate(tall,"cooking",20,tall.recipes)
assert(tall.frame.h > 768 and not tall.__qit_column)
F.layout_stack(tall)
assert(tall.__qit_column and tall.frame.h<=764)
assert(tall.recipes.x > tall.stats_dialog.x+tall.stats[1].cap.w)
inside(tall,"recipes"); inside(tall,"cooking")
local y=tall.recipes.y
local rebuilds=tall.CC.recipes.refills+tall.CC.cooking.refills
for i=1,10 do F.layout_stack(tall) end
assert(tall.recipes.y==y)
assert(rebuilds==tall.CC.recipes.refills+tall.CC.cooking.refills)
tall.desc.h=tall.desc.h+25
F.layout_stack(tall)
assert(tall.__qit_column and tall.recipes.y==y+25, string.format("late change: col=%s y=%s expected=%s stats=%s",tostring(tall.__qit_column),tall.recipes.y,y+25,tall.stats_dialog.y))
F.layout_stack(tall)
inside(tall,"recipes"); inside(tall,"cooking")
tall:RemoveRecipesContainer("recipes")
tall:RemoveRecipesContainer("cooking")
tall.stats_dialog.h=90
populate(tall,"cooking",2,tall.stats_dialog)
F.layout_stack(tall)
assert(not tall.__qit_column and tall.cooking.x==20)
inside(tall,"cooking")

local narrow=fixture(590,250)
populate(narrow,"recipes",18,narrow.stats_dialog)
F.layout_stack(narrow)
assert(not narrow.__qit_column and narrow.recipes.x==20)

local stock=fixture(480)
populate(stock,"recipes",18,stock.stats_dialog)
populate(stock,"cooking",20,stock.recipes)
stock:Update()
assert(not stock.__qit_column and stock.recipes.x>20 and stock.frame.h<=768)
inside(stock,"recipes"); inside(stock,"cooking")

craft_on=false
cb.on_option_change()
local off=fixture(480)
populate(off,"recipes",18,off.stats_dialog)
populate(off,"cooking",20,off.recipes)
F.layout_stack(off)
assert(not off.__qit_column and off.recipes.x==20 and off.frame.h>768)
off:MoveRecipesRightVertical(0,{},"recipes")
assert(off.stock_moved)
""")
print("PASS Crafting Info stock and DOGMA final stack, two-grid column, steady hover, late height change, rebuild, narrow fallback and toggle")
print("Runtime: " + lua.eval("jit.version"))
