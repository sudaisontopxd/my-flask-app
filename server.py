from flask import Flask, Response
import base64

app = Flask(__name__)

# Paste your Lua script here
REAL_SCRIPT = """
-- Load UI libraries
loadstring(game:HttpGet("https://raw.githubusercontent.com/sudaisontopxd/FeedBack/refs/heads/main/PF"))()
local WindUI = loadstring(game:HttpGet("https://github.com/Footagesus/WindUI/releases/latest/download/main.lua"))()

-- Gradient function for text styling
local function gradient(text, startColor, endColor)
    local result = ""
    local length = #text
    for i = 1, length do
        local t = (i - 1) / math.max(length - 1, 1)
        local r = math.floor((startColor.R + (endColor.R - startColor.R) * t) * 255)
        local g = math.floor((startColor.G + (endColor.G - startColor.G) * t) * 255)
        local b = math.floor((startColor.B + (endColor.B - startColor.B) * t) * 255)
        result = result .. string.format('<font color="rgb(%d, %d, %d)">%s</font>', r, g, b, text:sub(i, i))
    end
    return result
end


-- Window setup
local Window = WindUI:CreateWindow({
    Title = "PhantomFlux | Sudais X",
    Icon = "rbxassetid://79794145409508",
    IconThemed = true,
    Author = "Sudais - Blox Fruits",
    Folder = "PhantomFluxSudaisX",
    Size = UDim2.fromOffset(580, 460),
    Transparent = true,
    Theme = "Dark",
    User = { Enabled = false },
    SideBarWidth = 200,
    ScrollBarEnabled = true,
    KeySystem = false,
})

Window:CreateTopbarButton("MyCustomButton1", "bird", function() print("clicked 1!") end, 990)
Window:CreateTopbarButton("MyCustomButton2", "droplet-off", function() print("clicked 2!") end, 989)
Window:CreateTopbarButton("MyCustomButton3", "battery-plus", function() print("clicked 3!!") end, 988)

Window:EditOpenButton({
    Title = "Open PhantomFlux By Sudais",
    Icon = "monitor",
    CornerRadius = UDim.new(0,16),
    StrokeThickness = 2,
    Color = ColorSequence.new(Color3.fromHex("FF0F7B"), Color3.fromHex("F89B29")),
    Draggable = true,
})

-- Tabs
local Tabs = {
    AboutTab = Window:Tab({ Title = "About Us", Icon = "info" }),
    FarmTab = Window:Tab({ Title = "Farm", Icon = "leaf" }),
    BringTab = Window:Tab({ Title = "Fruits", Icon = "arrow-down-from-line" }),
    PlayerTab = Window:Tab({ Title = "Player", Icon = "user-plus" }),
    TrollTab = Window:Tab({ Title = "Troll", Icon = "skull" }),
    RaidTab = Window:Tab({ Title = "Raid", Icon = "rail-symbol" }),
    TeleportTab = Window:Tab({ Title = "Teleport", Icon = "orbit" }),
    StatsTab = Window:Tab({ Title = "Stats", Icon = "flame" }),
}

Window:SelectTab(1)

-- About section
Tabs.AboutTab:Paragraph({
    Title = "Who Are We?",
    Icon = "user-circle",
    Desc = "PanScript is a script showcaser and very creative. Sudais is a Luau & C# dev. He makes scripts."
})

Tabs.AboutTab:Paragraph({
    Title = "Discord Invites",
    Icon = "discord",
    Desc = "Join our communities for updates and support!"
})

Tabs.AboutTab:Button({
    Title = "Sudais X Cheats Discord Link (Click to Copy)",
    Icon = "link",
    Callback = function()
        setclipboard("https://discord.gg/yzuWzSpCg7")
        WindUI:Notify({Title = "Copied!", Content = "Sudais X Cheats Discord link copied!", Duration = 3})
    end,
})

	function GetCountMaterials(MaterialName)
		local Inventory = (game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("getInventory");
		for i, v in pairs(Inventory) do
			if v.Name == MaterialName then
				return v.Count;
			end;
		end;
	end;

local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

--// Toggle manually
_G.WalkWater = true -- set true/false to enable or disable

spawn(function()
    while task.wait(0.2) do
        pcall(function()
            if _G.WalkWater then
                Workspace.Map["WaterBase-Plane"].Size = Vector3.new(1000, 112, 1000)
            else
                Workspace.Map["WaterBase-Plane"].Size = Vector3.new(1000, 80, 1000)
            end
        end)
    end
end)



if game.PlaceId == 2753915549 then
	World1 = true;
elseif game.PlaceId == 4442272183 then
	World2 = true;
elseif game.PlaceId == 7449423635 then
	World3 = true;
end;


function topos(pos)
	task.spawn(function()
		pcall(function()
			if game.Players.LocalPlayer.Character.Humanoid.Sit == true then
				game.Players.LocalPlayer.Character.Humanoid.Sit = true;
			end;
			local player = (game:GetService("Players")).LocalPlayer;
			local character = player.Character;
			local humanoidRootPart = character.HumanoidRootPart;
			if player:DistanceFromCharacter(pos.Position) <= 50 then
				humanoidRootPart.CFrame = pos;
				if character:FindFirstChild("Root") then
					character.Root:Destroy();
					wait();
					topos(humanoidRootPart.CFrame);
					wait();
				end;
				if character:FindFirstChild("Root") then
					character.Root:Remove();
				end;
			elseif not character:FindFirstChild("Root") then
				local rootPart = Instance.new("Part", character);
				rootPart.Size = Vector3.new(1, 0.5, 1);
				rootPart.Name = "Root";
				rootPart.Anchored = true;
				rootPart.Transparency = 1;
				rootPart.CanCollide = false;
				rootPart.CFrame = humanoidRootPart.CFrame;
			end;
			local distance = (humanoidRootPart.Position - pos.Position).Magnitude;
			local tweenService = game:GetService("TweenService");
			local tweenInfo = TweenInfo.new(distance / _G.Settings.Setting["Player Tween Speed"], Enum.EasingStyle.Linear);
			local success, tweenError = pcall(function()
				local tween = tweenService:Create(character.Root, tweenInfo, {
					CFrame = pos
				});
				tween:Play();
			end);
			if _G.StopTween == true then
				tween:Cancel();
				_G.Clip = false;
			end;
			if not success then
				return tweenError;
			end;
			character.Root.CFrame = humanoidRootPart.CFrame;
			if success and character:FindFirstChild("Root") then
				pcall(function()
					local distanceFromTarget = (humanoidRootPart.Position - pos.Position).Magnitude;
					if distanceFromTarget >= 50 then
						task.spawn(function()
							pcall(function()
								if (character.Root.Position - humanoidRootPart.Position).Magnitude > 200 then
									character.Root.CFrame = humanoidRootPart.CFrame;
								else
									humanoidRootPart.CFrame = character.Root.CFrame;
								end;
							end);
						end);
					elseif distanceFromTarget >= 25 and distanceFromTarget < 40 then
						humanoidRootPart.CFrame = pos;
					elseif distanceFromTarget < 25 then
						humanoidRootPart.CFrame = pos;
					end;
				end);
			end;
			local stoppos = {};
			function stoppos:Stop()
				tween:Cancel();
			end;
			return stoppos;
		end);
	end);
end;

_G.FastAttack = true

if _G.FastAttack then
    local _ENV = (getgenv or getrenv or getfenv)()

    local function SafeWaitForChild(parent, childName)
        local success, result = pcall(function()
            return parent:WaitForChild(childName)
        end)
        if not success or not result then
            warn("send this to sudais: " .. childName)
        end
        return result
    end

    local function WaitChilds(path, ...)
        local last = path
        for _, child in {...} do
            last = last:FindFirstChild(child) or SafeWaitForChild(last, child)
            if not last then break end
        end
        return last
    end

    local VirtualInputManager = game:GetService("VirtualInputManager")
    local CollectionService = game:GetService("CollectionService")
    local ReplicatedStorage = game:GetService("ReplicatedStorage")
    local TeleportService = game:GetService("TeleportService")
    local RunService = game:GetService("RunService")
    local Players = game:GetService("Players")
    local Player = Players.LocalPlayer

    if not Player then
        warn("fuck off")
        return
    end

    local Remotes = SafeWaitForChild(ReplicatedStorage, "Remotes")
    if not Remotes then return end

    local Validator = SafeWaitForChild(Remotes, "Validator")
    local CommF = SafeWaitForChild(Remotes, "CommF_")
    local CommE = SafeWaitForChild(Remotes, "CommE")

    local ChestModels = SafeWaitForChild(workspace, "ChestModels")
    local WorldOrigin = SafeWaitForChild(workspace, "_WorldOrigin")
    local Characters = SafeWaitForChild(workspace, "Characters")
    local Enemies = SafeWaitForChild(workspace, "Enemies")
    local Map = SafeWaitForChild(workspace, "Map")

    local EnemySpawns = SafeWaitForChild(WorldOrigin, "EnemySpawns")
    local Locations = SafeWaitForChild(WorldOrigin, "Locations")

    local RenderStepped = RunService.RenderStepped
    local Heartbeat = RunService.Heartbeat
    local Stepped = RunService.Stepped

    local Modules = SafeWaitForChild(ReplicatedStorage, "Modules")
    local Net = SafeWaitForChild(Modules, "Net")

    local sethiddenproperty = sethiddenproperty or function(...) return ... end
    local setupvalue = setupvalue or (debug and debug.setupvalue)
    local getupvalue = getupvalue or (debug and debug.getupvalue)

    local Settings = {
        AutoClick = true,
        ClickDelay = 0
    }

    local Module = {}

    Module.FastAttack = (function()
        if _ENV.rz_FastAttack then
            return _ENV.rz_FastAttack
        end

        local FastAttack = {
            Distance = 100,
            attackMobs = true,
            attackPlayers = true,
            Equipped = nil
        }

        local RegisterAttack = SafeWaitForChild(Net, "RE/RegisterAttack")
        local RegisterHit = SafeWaitForChild(Net, "RE/RegisterHit")

        local function IsAlive(character)
            return character and character:FindFirstChild("Humanoid") and character.Humanoid.Health > 0
        end

        local function ProcessEnemies(OthersEnemies, Folder)
            local BasePart = nil
            for _, Enemy in Folder:GetChildren() do
                local Head = Enemy:FindFirstChild("Head")
                if Head and IsAlive(Enemy) and Player:DistanceFromCharacter(Head.Position) < FastAttack.Distance then
                    if Enemy ~= Player.Character then
                        table.insert(OthersEnemies, { Enemy, Head })
                        BasePart = Head
                    end
                end
            end
            return BasePart
        end

        function FastAttack:Attack(BasePart, OthersEnemies)
            if not BasePart or #OthersEnemies == 0 then return end
            RegisterAttack:FireServer(Settings.ClickDelay or 0)
            RegisterHit:FireServer(BasePart, OthersEnemies)
        end

        function FastAttack:AttackNearest()
            local OthersEnemies = {}
            local Part1 = ProcessEnemies(OthersEnemies, Enemies)
            local Part2 = ProcessEnemies(OthersEnemies, Characters)

            local character = Player.Character
            if not character then return end
            local equippedWeapon = character:FindFirstChildOfClass("Tool")

            if equippedWeapon and equippedWeapon:FindFirstChild("LeftClickRemote") then
                for _, enemyData in ipairs(OthersEnemies) do
                    local enemy = enemyData[1]
                    local direction = (enemy.HumanoidRootPart.Position - character:GetPivot().Position).Unit
                    pcall(function()
                        equippedWeapon.LeftClickRemote:FireServer(direction, 1)
                    end)
                end
            elseif #OthersEnemies > 0 then
                self:Attack(Part1 or Part2, OthersEnemies)
            else
                task.wait(0)
            end
        end

        function FastAttack:BladeHits()
            local Equipped = IsAlive(Player.Character) and Player.Character:FindFirstChildOfClass("Tool")
            if Equipped and Equipped.ToolTip ~= "Gun" then
                self:AttackNearest()
            else
                task.wait(0)
            end
        end

        task.spawn(function()
            while task.wait(Settings.ClickDelay) do
                if Settings.AutoClick then
                    FastAttack:BladeHits()
                end
            end
        end)

        _ENV.rz_FastAttack = FastAttack
        return FastAttack
    end)()
end



Tabs.FarmTab:Section({Title = "Automation", Icon = "robot"})

--// Services
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")
local RunService = game:GetService("RunService")
local LocalPlayer = Players.LocalPlayer

--// Globals
_G.Settings = _G.Settings or { Main = {} }
_G.Settings.Main["Selected Weapon"] = _G.Settings.Main["Selected Weapon"] or "Combat"

local Mon, NameQuest, LevelQuest, NameMon, CFrameQuest, CFrameMon

--// Utility functions
function topos(cf)
    local hrp = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
    if not hrp then return end
    local distance = (hrp.Position - cf.Position).Magnitude
    local tween = TweenService:Create(hrp, TweenInfo.new(distance / 350, Enum.EasingStyle.Linear), {CFrame = cf})
    tween:Play()
    tween.Completed:Wait()
end

function EquipWeapon(weapon)
    if LocalPlayer.Backpack:FindFirstChild(weapon) then
        LocalPlayer.Character.Humanoid:EquipTool(LocalPlayer.Backpack[weapon])
    end
end

function UnEquipWeapon(weapon)
    if LocalPlayer.Character:FindFirstChild(weapon) then
        LocalPlayer.Character:FindFirstChild(weapon).Parent = LocalPlayer.Backpack
    end
end

function AutoHaki()
    if not LocalPlayer.Character:FindFirstChild("HasBuso") then
        ReplicatedStorage.Remotes.CommF_:InvokeServer("Buso")
    end
end

function CheckQuest()
	MyLevel = (game:GetService("Players")).LocalPlayer.Data.Level.Value;
	if World1 then
		if MyLevel == 1 or MyLevel <= 9 then
			Mon = "Bandit";
			LevelQuest = 1;
			NameQuest = "BanditQuest1";
			NameMon = "Bandit";
			CFrameQuest = CFrame.new(1059.37195, 15.4495068, 1550.4231, 0.939700544, -0, -0.341998369, 0, 1, -0, 0.341998369, 0, 0.939700544);
			CFrameMon = CFrame.new(1045.962646484375, 27.00250816345215, 1560.8203125);
		elseif MyLevel == 10 or MyLevel <= 14 then
			Mon = "Monkey";
			LevelQuest = 1;
			NameQuest = "JungleQuest";
			NameMon = "Monkey";
			CFrameQuest = CFrame.new(-1598.08911, 35.5501175, 153.377838, 0, 0, 1, 0, 1, -0, -1, 0, 0);
			CFrameMon = CFrame.new(-1448.51806640625, 67.85301208496094, 11.46579647064209);
		elseif MyLevel == 15 or MyLevel <= 29 then
			Mon = "Gorilla";
			LevelQuest = 2;
			NameQuest = "JungleQuest";
			NameMon = "Gorilla";
			CFrameQuest = CFrame.new(-1598.08911, 35.5501175, 153.377838, 0, 0, 1, 0, 1, -0, -1, 0, 0);
			CFrameMon = CFrame.new(-1129.8836669921875, 40.46354675292969, -525.4237060546875);
		elseif MyLevel == 30 or MyLevel <= 39 then
			Mon = "Pirate";
			LevelQuest = 1;
			NameQuest = "BuggyQuest1";
			NameMon = "Pirate";
			CFrameQuest = CFrame.new(-1141.07483, 4.10001802, 3831.5498, 0.965929627, -0, -0.258804798, 0, 1, -0, 0.258804798, 0, 0.965929627);
			CFrameMon = CFrame.new(-1103.513427734375, 13.752052307128906, 3896.091064453125);
		elseif MyLevel == 40 or MyLevel <= 59 then
			Mon = "Brute";
			LevelQuest = 2;
			NameQuest = "BuggyQuest1";
			NameMon = "Brute";
			CFrameQuest = CFrame.new(-1141.07483, 4.10001802, 3831.5498, 0.965929627, -0, -0.258804798, 0, 1, -0, 0.258804798, 0, 0.965929627);
			CFrameMon = CFrame.new(-1140.083740234375, 14.809885025024414, 4322.92138671875);
		elseif MyLevel == 60 or MyLevel <= 74 then
			Mon = "Desert Bandit";
			LevelQuest = 1;
			NameQuest = "DesertQuest";
			NameMon = "Desert Bandit";
			CFrameQuest = CFrame.new(894.488647, 5.14000702, 4392.43359, 0.819155693, -0, -0.573571265, 0, 1, -0, 0.573571265, 0, 0.819155693);
			CFrameMon = CFrame.new(924.7998046875, 6.44867467880249, 4481.5859375);
		elseif MyLevel == 75 or MyLevel <= 89 then
			Mon = "Desert Officer";
			LevelQuest = 2;
			NameQuest = "DesertQuest";
			NameMon = "Desert Officer";
			CFrameQuest = CFrame.new(894.488647, 5.14000702, 4392.43359, 0.819155693, -0, -0.573571265, 0, 1, -0, 0.573571265, 0, 0.819155693);
			CFrameMon = CFrame.new(1608.2822265625, 8.614224433898926, 4371.00732421875);
		elseif MyLevel == 90 or MyLevel <= 99 then
			Mon = "Snow Bandit";
			LevelQuest = 1;
			NameQuest = "SnowQuest";
			NameMon = "Snow Bandit";
			CFrameQuest = CFrame.new(1389.74451, 88.1519318, -1298.90796, -0.342042685, 0, 0.939684391, 0, 1, 0, -0.939684391, 0, -0.342042685);
			CFrameMon = CFrame.new(1354.347900390625, 87.27277374267578, -1393.946533203125);
		elseif MyLevel == 100 or MyLevel <= 119 then
			Mon = "Snowman";
			LevelQuest = 2;
			NameQuest = "SnowQuest";
			NameMon = "Snowman";
			CFrameQuest = CFrame.new(1389.74451, 88.1519318, -1298.90796, -0.342042685, 0, 0.939684391, 0, 1, 0, -0.939684391, 0, -0.342042685);
			CFrameMon = CFrame.new(1201.6412353515625, 144.57958984375, -1550.0670166015625);
		elseif MyLevel == 120 or MyLevel <= 149 then
			Mon = "Chief Petty Officer";
			LevelQuest = 1;
			NameQuest = "MarineQuest2";
			NameMon = "Chief Petty Officer";
			CFrameQuest = CFrame.new(-5039.58643, 27.3500385, 4324.68018, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-4881.23095703125, 22.65204429626465, 4273.75244140625);
		elseif MyLevel == 150 or MyLevel <= 174 then
			Mon = "Sky Bandit";
			LevelQuest = 1;
			NameQuest = "SkyQuest";
			NameMon = "Sky Bandit";
			CFrameQuest = CFrame.new(-4839.53027, 716.368591, -2619.44165, 0.866007268, 0, 0.500031412, 0, 1, 0, -0.500031412, 0, 0.866007268);
			CFrameMon = CFrame.new(-4953.20703125, 295.74420166015625, -2899.22900390625);
		elseif MyLevel == 175 or MyLevel <= 189 then
			Mon = "Dark Master";
			LevelQuest = 2;
			NameQuest = "SkyQuest";
			NameMon = "Dark Master";
			CFrameQuest = CFrame.new(-4839.53027, 716.368591, -2619.44165, 0.866007268, 0, 0.500031412, 0, 1, 0, -0.500031412, 0, 0.866007268);
			CFrameMon = CFrame.new(-5259.8447265625, 391.3976745605469, -2229.035400390625);
		elseif MyLevel == 190 or MyLevel <= 209 then
			Mon = "Prisoner";
			LevelQuest = 1;
			NameQuest = "PrisonerQuest";
			NameMon = "Prisoner";
			CFrameQuest = CFrame.new(5308.93115, 1.65517521, 475.120514, -0.0894274712, -0.00000000500292918, -0.995993316, 0.00000000160817859, 1, -0.00000000516744869, 0.995993316, -0.00000000206384709, -0.0894274712);
			CFrameMon = CFrame.new(5098.9736328125, -0.3204058110713959, 474.2373352050781);
		elseif MyLevel == 210 or MyLevel <= 249 then
			Mon = "Dangerous Prisoner";
			LevelQuest = 2;
			NameQuest = "PrisonerQuest";
			NameMon = "Dangerous Prisoner";
			CFrameQuest = CFrame.new(5308.93115, 1.65517521, 475.120514, -0.0894274712, -0.00000000500292918, -0.995993316, 0.00000000160817859, 1, -0.00000000516744869, 0.995993316, -0.00000000206384709, -0.0894274712);
			CFrameMon = CFrame.new(5654.5634765625, 15.633401870727539, 866.2991943359375);
		elseif MyLevel == 250 or MyLevel <= 274 then
			Mon = "Toga Warrior";
			LevelQuest = 1;
			NameQuest = "ColosseumQuest";
			NameMon = "Toga Warrior";
			CFrameQuest = CFrame.new(-1580.04663, 6.35000277, -2986.47534, -0.515037298, 0, -0.857167721, 0, 1, 0, 0.857167721, 0, -0.515037298);
			CFrameMon = CFrame.new(-1820.21484375, 51.68385696411133, -2740.6650390625);
		elseif MyLevel == 275 or MyLevel <= 299 then
			Mon = "Gladiator";
			LevelQuest = 2;
			NameQuest = "ColosseumQuest";
			NameMon = "Gladiator";
			CFrameQuest = CFrame.new(-1580.04663, 6.35000277, -2986.47534, -0.515037298, 0, -0.857167721, 0, 1, 0, 0.857167721, 0, -0.515037298);
			CFrameMon = CFrame.new(-1292.838134765625, 56.380882263183594, -3339.031494140625);
		elseif MyLevel == 300 or MyLevel <= 324 then
			Mon = "Military Soldier";
			LevelQuest = 1;
			NameQuest = "MagmaQuest";
			NameMon = "Military Soldier";
			CFrameQuest = CFrame.new(-5313.37012, 10.9500084, 8515.29395, -0.499959469, 0, 0.866048813, 0, 1, 0, -0.866048813, 0, -0.499959469);
			CFrameMon = CFrame.new(-5411.16455078125, 11.081554412841797, 8454.29296875);
		elseif MyLevel == 325 or MyLevel <= 374 then
			Mon = "Military Spy";
			LevelQuest = 2;
			NameQuest = "MagmaQuest";
			NameMon = "Military Spy";
			CFrameQuest = CFrame.new(-5313.37012, 10.9500084, 8515.29395, -0.499959469, 0, 0.866048813, 0, 1, 0, -0.866048813, 0, -0.499959469);
			CFrameMon = CFrame.new(-5802.8681640625, 86.26241302490234, 8828.859375);
		elseif MyLevel == 375 or MyLevel <= 399 then
			Mon = "Fishman Warrior";
			LevelQuest = 1;
			NameQuest = "FishmanQuest";
			NameMon = "Fishman Warrior";
			CFrameQuest = CFrame.new(61122.65234375, 18.497442245483, 1569.3997802734);
			CFrameMon = CFrame.new(60878.30078125, 18.482830047607422, 1543.7574462890625);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(61163.8515625, 11.6796875, 1819.7841796875));
			end;
		elseif MyLevel == 400 or MyLevel <= 449 then
			Mon = "Fishman Commando";
			LevelQuest = 2;
			NameQuest = "FishmanQuest";
			NameMon = "Fishman Commando";
			CFrameQuest = CFrame.new(61122.65234375, 18.497442245483, 1569.3997802734);
			CFrameMon = CFrame.new(61922.6328125, 18.482830047607422, 1493.934326171875);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(61163.8515625, 11.6796875, 1819.7841796875));
			end;
		elseif MyLevel == 450 or MyLevel <= 474 then
			Mon = "God's Guard";
			LevelQuest = 1;
			NameQuest = "SkyExp1Quest";
			NameMon = "God's Guard";
			CFrameQuest = CFrame.new(-4721.88867, 843.874695, -1949.96643, 0.996191859, -0, -0.0871884301, 0, 1, -0, 0.0871884301, 0, 0.996191859);
			CFrameMon = CFrame.new(-4710.04296875, 845.2769775390625, -1927.3079833984375);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-4607.82275, 872.54248, -1667.55688));
			end;
		elseif MyLevel == 475 or MyLevel <= 524 then
			Mon = "Shanda";
			LevelQuest = 2;
			NameQuest = "SkyExp1Quest";
			NameMon = "Shanda";
			CFrameQuest = CFrame.new(-7859.09814, 5544.19043, -381.476196, -0.422592998, 0, 0.906319618, 0, 1, 0, -0.906319618, 0, -0.422592998);
			CFrameMon = CFrame.new(-7678.48974609375, 5566.40380859375, -497.2156066894531);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-7894.6176757813, 5547.1416015625, -380.29119873047));
			end;
		elseif MyLevel == 525 or MyLevel <= 549 then
			Mon = "Royal Squad";
			LevelQuest = 1;
			NameQuest = "SkyExp2Quest";
			NameMon = "Royal Squad";
			CFrameQuest = CFrame.new(-7906.81592, 5634.6626, -1411.99194, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-7624.25244140625, 5658.13330078125, -1467.354248046875);
		elseif MyLevel == 550 or MyLevel <= 624 then
			Mon = "Royal Soldier";
			LevelQuest = 2;
			NameQuest = "SkyExp2Quest";
			NameMon = "Royal Soldier";
			CFrameQuest = CFrame.new(-7906.81592, 5634.6626, -1411.99194, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-7836.75341796875, 5645.6640625, -1790.6236572265625);
		elseif MyLevel == 625 or MyLevel <= 649 then
			Mon = "Galley Pirate";
			LevelQuest = 1;
			NameQuest = "FountainQuest";
			NameMon = "Galley Pirate";
			CFrameQuest = CFrame.new(5259.81982, 37.3500175, 4050.0293, 0.087131381, 0, 0.996196866, 0, 1, 0, -0.996196866, 0, 0.087131381);
			CFrameMon = CFrame.new(5551.02197265625, 78.90135192871094, 3930.412841796875);
		elseif MyLevel >= 650 then
			Mon = "Galley Captain";
			LevelQuest = 2;
			NameQuest = "FountainQuest";
			NameMon = "Galley Captain";
			CFrameQuest = CFrame.new(5259.81982, 37.3500175, 4050.0293, 0.087131381, 0, 0.996196866, 0, 1, 0, -0.996196866, 0, 0.087131381);
			CFrameMon = CFrame.new(5441.95166015625, 42.50205993652344, 4950.09375);
		end;
	elseif World2 then
		if MyLevel == 700 or MyLevel <= 724 then
			Mon = "Raider";
			LevelQuest = 1;
			NameQuest = "Area1Quest";
			NameMon = "Raider";
			CFrameQuest = CFrame.new(-429.543518, 71.7699966, 1836.18188, -0.22495985, 0, -0.974368095, 0, 1, 0, 0.974368095, 0, -0.22495985);
			CFrameMon = CFrame.new(-728.3267211914062, 52.779319763183594, 2345.7705078125);
		elseif MyLevel == 725 or MyLevel <= 774 then
			Mon = "Mercenary";
			LevelQuest = 2;
			NameQuest = "Area1Quest";
			NameMon = "Mercenary";
			CFrameQuest = CFrame.new(-429.543518, 71.7699966, 1836.18188, -0.22495985, 0, -0.974368095, 0, 1, 0, 0.974368095, 0, -0.22495985);
			CFrameMon = CFrame.new(-1004.3244018554688, 80.15886688232422, 1424.619384765625);
		elseif MyLevel == 775 or MyLevel <= 799 then
			Mon = "Swan Pirate";
			LevelQuest = 1;
			NameQuest = "Area2Quest";
			NameMon = "Swan Pirate";
			CFrameQuest = CFrame.new(638.43811, 71.769989, 918.282898, 0.139203906, 0, 0.99026376, 0, 1, 0, -0.99026376, 0, 0.139203906);
			CFrameMon = CFrame.new(1068.664306640625, 137.61428833007812, 1322.1060791015625);
		elseif MyLevel == 800 or MyLevel <= 874 then
			Mon = "Factory Staff";
			NameQuest = "Area2Quest";
			LevelQuest = 2;
			NameMon = "Factory Staff";
			CFrameQuest = CFrame.new(632.698608, 73.1055908, 918.666321, -0.0319722369, 0.000000000896074881, -0.999488771, 0.000000000136326533, 1, 0.000000000892172336, 0.999488771, -0.000000000107732087, -0.0319722369);
			CFrameMon = CFrame.new(73.07867431640625, 81.86344146728516, -27.470672607421875);
		elseif MyLevel == 875 or MyLevel <= 899 then
			Mon = "Marine Lieutenant";
			LevelQuest = 1;
			NameQuest = "MarineQuest3";
			NameMon = "Marine Lieutenant";
			CFrameQuest = CFrame.new(-2440.79639, 71.7140732, -3216.06812, 0.866007268, 0, 0.500031412, 0, 1, 0, -0.500031412, 0, 0.866007268);
			CFrameMon = CFrame.new(-2821.372314453125, 75.89727783203125, -3070.089111328125);
		elseif MyLevel == 900 or MyLevel <= 949 then
			Mon = "Marine Captain";
			LevelQuest = 2;
			NameQuest = "MarineQuest3";
			NameMon = "Marine Captain";
			CFrameQuest = CFrame.new(-2440.79639, 71.7140732, -3216.06812, 0.866007268, 0, 0.500031412, 0, 1, 0, -0.500031412, 0, 0.866007268);
			CFrameMon = CFrame.new(-1861.2310791015625, 80.17658233642578, -3254.697509765625);
		elseif MyLevel == 950 or MyLevel <= 974 then
			Mon = "Zombie";
			LevelQuest = 1;
			NameQuest = "ZombieQuest";
			NameMon = "Zombie";
			CFrameQuest = CFrame.new(-5497.06152, 47.5923004, -795.237061, -0.29242146, 0, -0.95628953, 0, 1, 0, 0.95628953, 0, -0.29242146);
			CFrameMon = CFrame.new(-5657.77685546875, 78.96973419189453, -928.68701171875);
		elseif MyLevel == 975 or MyLevel <= 999 then
			Mon = "Vampire";
			LevelQuest = 2;
			NameQuest = "ZombieQuest";
			NameMon = "Vampire";
			CFrameQuest = CFrame.new(-5497.06152, 47.5923004, -795.237061, -0.29242146, 0, -0.95628953, 0, 1, 0, 0.95628953, 0, -0.29242146);
			CFrameMon = CFrame.new(-6037.66796875, 32.18463897705078, -1340.6597900390625);
		elseif MyLevel == 1000 or MyLevel <= 1049 then
			Mon = "Snow Trooper";
			LevelQuest = 1;
			NameQuest = "SnowMountainQuest";
			NameMon = "Snow Trooper";
			CFrameQuest = CFrame.new(609.858826, 400.119904, -5372.25928, -0.374604106, 0, 0.92718488, 0, 1, 0, -0.92718488, 0, -0.374604106);
			CFrameMon = CFrame.new(549.1473388671875, 427.3870544433594, -5563.69873046875);
		elseif MyLevel == 1050 or MyLevel <= 1099 then
			Mon = "Winter Warrior";
			LevelQuest = 2;
			NameQuest = "SnowMountainQuest";
			NameMon = "Winter Warrior";
			CFrameQuest = CFrame.new(609.858826, 400.119904, -5372.25928, -0.374604106, 0, 0.92718488, 0, 1, 0, -0.92718488, 0, -0.374604106);
			CFrameMon = CFrame.new(1142.7451171875, 475.6398010253906, -5199.41650390625);
		elseif MyLevel == 1100 or MyLevel <= 1124 then
			Mon = "Lab Subordinate";
			LevelQuest = 1;
			NameQuest = "IceSideQuest";
			NameMon = "Lab Subordinate";
			CFrameQuest = CFrame.new(-6064.06885, 15.2422857, -4902.97852, 0.453972578, -0, -0.891015649, 0, 1, -0, 0.891015649, 0, 0.453972578);
			CFrameMon = CFrame.new(-5707.4716796875, 15.951709747314453, -4513.39208984375);
		elseif MyLevel == 1125 or MyLevel <= 1174 then
			Mon = "Horned Warrior";
			LevelQuest = 2;
			NameQuest = "IceSideQuest";
			NameMon = "Horned Warrior";
			CFrameQuest = CFrame.new(-6064.06885, 15.2422857, -4902.97852, 0.453972578, -0, -0.891015649, 0, 1, -0, 0.891015649, 0, 0.453972578);
			CFrameMon = CFrame.new(-6341.36669921875, 15.951770782470703, -5723.162109375);
		elseif MyLevel == 1175 or MyLevel <= 1199 then
			Mon = "Magma Ninja";
			LevelQuest = 1;
			NameQuest = "FireSideQuest";
			NameMon = "Magma Ninja";
			CFrameQuest = CFrame.new(-5428.03174, 15.0622921, -5299.43457, -0.882952213, 0, 0.469463557, 0, 1, 0, -0.469463557, 0, -0.882952213);
			CFrameMon = CFrame.new(-5449.6728515625, 76.65874481201172, -5808.20068359375);
		elseif MyLevel == 1200 or MyLevel <= 1249 then
			Mon = "Lava Pirate";
			LevelQuest = 2;
			NameQuest = "FireSideQuest";
			NameMon = "Lava Pirate";
			CFrameQuest = CFrame.new(-5428.03174, 15.0622921, -5299.43457, -0.882952213, 0, 0.469463557, 0, 1, 0, -0.469463557, 0, -0.882952213);
			CFrameMon = CFrame.new(-5213.33154296875, 49.73788070678711, -4701.451171875);
		elseif MyLevel == 1250 or MyLevel <= 1274 then
			Mon = "Ship Deckhand";
			LevelQuest = 1;
			NameQuest = "ShipQuest1";
			NameMon = "Ship Deckhand";
			CFrameQuest = CFrame.new(1037.80127, 125.092171, 32911.6016);
			CFrameMon = CFrame.new(1212.0111083984375, 150.79205322265625, 33059.24609375);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(923.21252441406, 126.9760055542, 32852.83203125));
			end;
		elseif MyLevel == 1275 or MyLevel <= 1299 then
			Mon = "Ship Engineer";
			LevelQuest = 2;
			NameQuest = "ShipQuest1";
			NameMon = "Ship Engineer";
			CFrameQuest = CFrame.new(1037.80127, 125.092171, 32911.6016);
			CFrameMon = CFrame.new(919.4786376953125, 43.54401397705078, 32779.96875);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(923.21252441406, 126.9760055542, 32852.83203125));
			end;
		elseif MyLevel == 1300 or MyLevel <= 1324 then
			Mon = "Ship Steward";
			LevelQuest = 1;
			NameQuest = "ShipQuest2";
			NameMon = "Ship Steward";
			CFrameQuest = CFrame.new(968.80957, 125.092171, 33244.125);
			CFrameMon = CFrame.new(919.4385375976562, 129.55599975585938, 33436.03515625);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(923.21252441406, 126.9760055542, 32852.83203125));
			end;
		elseif MyLevel == 1325 or MyLevel <= 1349 then
			Mon = "Ship Officer";
			LevelQuest = 2;
			NameQuest = "ShipQuest2";
			NameMon = "Ship Officer";
			CFrameQuest = CFrame.new(968.80957, 125.092171, 33244.125);
			CFrameMon = CFrame.new(1036.0179443359375, 181.4390411376953, 33315.7265625);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(923.21252441406, 126.9760055542, 32852.83203125));
			end;
		elseif MyLevel == 1350 or MyLevel <= 1374 then
			Mon = "Arctic Warrior";
			LevelQuest = 1;
			NameQuest = "FrostQuest";
			NameMon = "Arctic Warrior";
			CFrameQuest = CFrame.new(5667.6582, 26.7997818, -6486.08984, -0.933587909, 0, -0.358349502, 0, 1, 0, 0.358349502, 0, -0.933587909);
			CFrameMon = CFrame.new(5966.24609375, 62.97002029418945, -6179.3828125);
			if _G.Settings.Main["Auto Farm"] and (CFrameQuest.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude > 10000 then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-6508.5581054688, 5000.034996032715, -132.83953857422));
			end;
		elseif MyLevel == 1375 or MyLevel <= 1424 then
			Mon = "Snow Lurker";
			LevelQuest = 2;
			NameQuest = "FrostQuest";
			NameMon = "Snow Lurker";
			CFrameQuest = CFrame.new(5667.6582, 26.7997818, -6486.08984, -0.933587909, 0, -0.358349502, 0, 1, 0, 0.358349502, 0, -0.933587909);
			CFrameMon = CFrame.new(5407.07373046875, 69.19437408447266, -6880.88037109375);
		elseif MyLevel == 1425 or MyLevel <= 1449 then
			Mon = "Sea Soldier";
			LevelQuest = 1;
			NameQuest = "ForgottenQuest";
			NameMon = "Sea Soldier";
			CFrameQuest = CFrame.new(-3054.44458, 235.544281, -10142.8193, 0.990270376, -0, -0.13915664, 0, 1, -0, 0.13915664, 0, 0.990270376);
			CFrameMon = CFrame.new(-3028.2236328125, 64.67451477050781, -9775.4267578125);
		elseif MyLevel >= 1450 then
			Mon = "Water Fighter";
			LevelQuest = 2;
			NameQuest = "ForgottenQuest";
			NameMon = "Water Fighter";
			CFrameQuest = CFrame.new(-3054.44458, 235.544281, -10142.8193, 0.990270376, -0, -0.13915664, 0, 1, -0, 0.13915664, 0, 0.990270376);
			CFrameMon = CFrame.new(-3352.9013671875, 285.01556396484375, -10534.841796875);
		end;
	elseif World3 then
		if MyLevel == 1500 or MyLevel <= 1524 then
			Mon = "Pirate Millionaire";
			LevelQuest = 1;
			NameQuest = "PiratePortQuest";
			NameMon = "Pirate Millionaire";
			CFrameQuest = CFrame.new(-290.074677, 42.9034653, 5581.58984, 0.965929627, -0, -0.258804798, 0, 1, -0, 0.258804798, 0, 0.965929627);
			CFrameMon = CFrame.new(-245.9963836669922, 47.30615234375, 5584.1005859375);
		elseif MyLevel == 1525 or MyLevel <= 1574 then
			Mon = "Pistol Billionaire";
			LevelQuest = 2;
			NameQuest = "PiratePortQuest";
			NameMon = "Pistol Billionaire";
			CFrameQuest = CFrame.new(-290.074677, 42.9034653, 5581.58984, 0.965929627, -0, -0.258804798, 0, 1, -0, 0.258804798, 0, 0.965929627);
			CFrameMon = CFrame.new(-187.3301544189453, 86.23987579345703, 6013.513671875);
		elseif MyLevel == 1575 or MyLevel <= 1599 then
			Mon = "Dragon Crew Warrior";
			LevelQuest = 1;
			NameQuest = "AmazonQuest";
			NameMon = "Dragon Crew Warrior";
			CFrameQuest = CFrame.new(5832.83594, 51.6806107, -1101.51563, 0.898790359, -0, -0.438378751, 0, 1, -0, 0.438378751, 0, 0.898790359);
			CFrameMon = CFrame.new(6141.140625, 51.35136413574219, -1340.738525390625);
		elseif MyLevel == 1600 or MyLevel <= 1624 then
			Mon = "Dragon Crew Archer [Lv. 1600]";
			NameQuest = "AmazonQuest";
			LevelQuest = 2;
			NameMon = "Dragon Crew Archer";
			CFrameQuest = CFrame.new(5833.1147460938, 51.60498046875, -1103.0693359375);
			CFrameMon = CFrame.new(6616.41748046875, 441.7670593261719, 446.0469970703125);
		elseif MyLevel == 1625 or MyLevel <= 1649 then
			Mon = "Female Islander";
			NameQuest = "AmazonQuest2";
			LevelQuest = 1;
			NameMon = "Female Islander";
			CFrameQuest = CFrame.new(5446.8793945313, 601.62945556641, 749.45672607422);
			CFrameMon = CFrame.new(4685.25830078125, 735.8078002929688, 815.3425903320312);
		elseif MyLevel == 1650 or MyLevel <= 1699 then
			Mon = "Giant Islander [Lv. 1650]";
			NameQuest = "AmazonQuest2";
			LevelQuest = 2;
			NameMon = "Giant Islander";
			CFrameQuest = CFrame.new(5446.8793945313, 601.62945556641, 749.45672607422);
			CFrameMon = CFrame.new(4729.09423828125, 590.436767578125, -36.97627639770508);
		elseif MyLevel == 1700 or MyLevel <= 1724 then
			Mon = "Marine Commodore";
			LevelQuest = 1;
			NameQuest = "MarineTreeIsland";
			NameMon = "Marine Commodore";
			CFrameQuest = CFrame.new(2180.54126, 27.8156815, -6741.5498, -0.965929747, 0, 0.258804798, 0, 1, 0, -0.258804798, 0, -0.965929747);
			CFrameMon = CFrame.new(2286.0078125, 73.13391876220703, -7159.80908203125);
		elseif MyLevel == 1725 or MyLevel <= 1774 then
			Mon = "Marine Rear Admiral [Lv. 1725]";
			NameMon = "Marine Rear Admiral";
			NameQuest = "MarineTreeIsland";
			LevelQuest = 2;
			CFrameQuest = CFrame.new(2179.98828125, 28.731239318848, -6740.0551757813);
			CFrameMon = CFrame.new(3656.773681640625, 160.52406311035156, -7001.5986328125);
		elseif MyLevel == 1775 or MyLevel <= 1799 then
			Mon = "Fishman Raider";
			LevelQuest = 1;
			NameQuest = "DeepForestIsland3";
			NameMon = "Fishman Raider";
			CFrameQuest = CFrame.new(-10581.6563, 330.872955, -8761.18652, -0.882952213, 0, 0.469463557, 0, 1, 0, -0.469463557, 0, -0.882952213);
			CFrameMon = CFrame.new(-10407.5263671875, 331.76263427734375, -8368.5166015625);
		elseif MyLevel == 1800 or MyLevel <= 1824 then
			Mon = "Fishman Captain";
			LevelQuest = 2;
			NameQuest = "DeepForestIsland3";
			NameMon = "Fishman Captain";
			CFrameQuest = CFrame.new(-10581.6563, 330.872955, -8761.18652, -0.882952213, 0, 0.469463557, 0, 1, 0, -0.469463557, 0, -0.882952213);
			CFrameMon = CFrame.new(-10994.701171875, 352.38140869140625, -9002.1103515625);
		elseif MyLevel == 1825 or MyLevel <= 1849 then
			Mon = "Forest Pirate";
			LevelQuest = 1;
			NameQuest = "DeepForestIsland";
			NameMon = "Forest Pirate";
			CFrameQuest = CFrame.new(-13234.04, 331.488495, -7625.40137, 0.707134247, -0, -0.707079291, 0, 1, -0, 0.707079291, 0, 0.707134247);
			CFrameMon = CFrame.new(-13274.478515625, 332.3781433105469, -7769.58056640625);
		elseif MyLevel == 1850 or MyLevel <= 1899 then
			Mon = "Mythological Pirate";
			LevelQuest = 2;
			NameQuest = "DeepForestIsland";
			NameMon = "Mythological Pirate";
			CFrameQuest = CFrame.new(-13234.04, 331.488495, -7625.40137, 0.707134247, -0, -0.707079291, 0, 1, -0, 0.707079291, 0, 0.707134247);
			CFrameMon = CFrame.new(-13680.607421875, 501.08154296875, -6991.189453125);
		elseif MyLevel == 1900 or MyLevel <= 1924 then
			Mon = "Jungle Pirate";
			LevelQuest = 1;
			NameQuest = "DeepForestIsland2";
			NameMon = "Jungle Pirate";
			CFrameQuest = CFrame.new(-12680.3818, 389.971039, -9902.01953, -0.0871315002, 0, 0.996196866, 0, 1, 0, -0.996196866, 0, -0.0871315002);
			CFrameMon = CFrame.new(-12256.16015625, 331.73828125, -10485.8369140625);
		elseif MyLevel == 1925 or MyLevel <= 1974 then
			Mon = "Musketeer Pirate";
			LevelQuest = 2;
			NameQuest = "DeepForestIsland2";
			NameMon = "Musketeer Pirate";
			CFrameQuest = CFrame.new(-12680.3818, 389.971039, -9902.01953, -0.0871315002, 0, 0.996196866, 0, 1, 0, -0.996196866, 0, -0.0871315002);
			CFrameMon = CFrame.new(-13457.904296875, 391.545654296875, -9859.177734375);
		elseif MyLevel == 1975 or MyLevel <= 1999 then
			Mon = "Reborn Skeleton";
			LevelQuest = 1;
			NameQuest = "HauntedQuest1";
			NameMon = "Reborn Skeleton";
			CFrameQuest = CFrame.new(-9479.2168, 141.215088, 5566.09277, 0, 0, 1, 0, 1, -0, -1, 0, 0);
			CFrameMon = CFrame.new(-8763.7236328125, 165.72299194335938, 6159.86181640625);
		elseif MyLevel == 2000 or MyLevel <= 2024 then
			Mon = "Living Zombie";
			LevelQuest = 2;
			NameQuest = "HauntedQuest1";
			NameMon = "Living Zombie";
			CFrameQuest = CFrame.new(-9479.2168, 141.215088, 5566.09277, 0, 0, 1, 0, 1, -0, -1, 0, 0);
			CFrameMon = CFrame.new(-10144.1318359375, 138.62667846679688, 5838.0888671875);
		elseif MyLevel == 2025 or MyLevel <= 2049 then
			Mon = "Demonic Soul";
			LevelQuest = 1;
			NameQuest = "HauntedQuest2";
			NameMon = "Demonic Soul";
			CFrameQuest = CFrame.new(-9516.99316, 172.017181, 6078.46533, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-9505.8720703125, 172.10482788085938, 6158.9931640625);
		elseif MyLevel == 2050 or MyLevel <= 2074 then
			Mon = "Posessed Mummy";
			LevelQuest = 2;
			NameQuest = "HauntedQuest2";
			NameMon = "Posessed Mummy";
			CFrameQuest = CFrame.new(-9516.99316, 172.017181, 6078.46533, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-9582.0224609375, 6.251527309417725, 6205.478515625);
		elseif MyLevel == 2075 or MyLevel <= 2099 then
			Mon = "Peanut Scout";
			LevelQuest = 1;
			NameQuest = "NutsIslandQuest";
			NameMon = "Peanut Scout";
			CFrameQuest = CFrame.new(-2104.3908691406, 38.104167938232, -10194.21875, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-2143.241943359375, 47.72198486328125, -10029.9951171875);
		elseif MyLevel == 2100 or MyLevel <= 2124 then
			Mon = "Peanut President";
			LevelQuest = 2;
			NameQuest = "NutsIslandQuest";
			NameMon = "Peanut President";
			CFrameQuest = CFrame.new(-2104.3908691406, 38.104167938232, -10194.21875, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-1859.35400390625, 38.10316848754883, -10422.4296875);
		elseif MyLevel == 2125 or MyLevel <= 2149 then
			Mon = "Ice Cream Chef";
			LevelQuest = 1;
			NameQuest = "IceCreamIslandQuest";
			NameMon = "Ice Cream Chef";
			CFrameQuest = CFrame.new(-820.64825439453, 65.819526672363, -10965.795898438, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-872.24658203125, 65.81957244873047, -10919.95703125);
		elseif MyLevel == 2150 or MyLevel <= 2199 then
			Mon = "Ice Cream Commander";
			LevelQuest = 2;
			NameQuest = "IceCreamIslandQuest";
			NameMon = "Ice Cream Commander";
			CFrameQuest = CFrame.new(-820.64825439453, 65.819526672363, -10965.795898438, 0, 0, -1, 0, 1, 0, 1, 0, 0);
			CFrameMon = CFrame.new(-558.06103515625, 112.04895782470703, -11290.7744140625);
		elseif MyLevel == 2200 or MyLevel <= 2224 then
			Mon = "Cookie Crafter";
			LevelQuest = 1;
			NameQuest = "CakeQuest1";
			NameMon = "Cookie Crafter";
			CFrameQuest = CFrame.new(-2021.32007, 37.7982254, -12028.7295, 0.957576931, -0.0000000880302053, 0.288177818, 0.000000069301187, 1, 0.0000000751931211, -0.288177818, -0.000000052032135, 0.957576931);
			CFrameMon = CFrame.new(-2374.13671875, 37.79826354980469, -12125.30859375);
		elseif MyLevel == 2225 or MyLevel <= 2249 then
			Mon = "Cake Guard";
			LevelQuest = 2;
			NameQuest = "CakeQuest1";
			NameMon = "Cake Guard";
			CFrameQuest = CFrame.new(-2021.32007, 37.7982254, -12028.7295, 0.957576931, -0.0000000880302053, 0.288177818, 0.000000069301187, 1, 0.0000000751931211, -0.288177818, -0.000000052032135, 0.957576931);
			CFrameMon = CFrame.new(-1598.3070068359375, 43.773197174072266, -12244.5810546875);
		elseif MyLevel == 2250 or MyLevel <= 2274 then
			Mon = "Baking Staff";
			LevelQuest = 1;
			NameQuest = "CakeQuest2";
			NameMon = "Baking Staff";
			CFrameQuest = CFrame.new(-1927.91602, 37.7981339, -12842.5391, -0.96804446, 0.0000000422142143, 0.250778586, 0.0000000474911062, 1, 0.0000000149904711, -0.250778586, 0.0000000264211941, -0.96804446);
			CFrameMon = CFrame.new(-1887.8099365234375, 77.6185073852539, -12998.3505859375);
		elseif MyLevel == 2275 or MyLevel <= 2299 then
			Mon = "Head Baker";
			LevelQuest = 2;
			NameQuest = "CakeQuest2";
			NameMon = "Head Baker";
			CFrameQuest = CFrame.new(-1927.91602, 37.7981339, -12842.5391, -0.96804446, 0.0000000422142143, 0.250778586, 0.0000000474911062, 1, 0.0000000149904711, -0.250778586, 0.0000000264211941, -0.96804446);
			CFrameMon = CFrame.new(-2216.188232421875, 82.884521484375, -12869.2939453125);
		elseif MyLevel == 2300 or MyLevel <= 2324 then
			Mon = "Cocoa Warrior";
			LevelQuest = 1;
			NameQuest = "ChocQuest1";
			NameMon = "Cocoa Warrior";
			CFrameQuest = CFrame.new(233.22836303710938, 29.876001358032227, -12201.2333984375);
			CFrameMon = CFrame.new(-21.55328369140625, 80.57499694824219, -12352.3876953125);
		elseif MyLevel == 2325 or MyLevel <= 2349 then
			Mon = "Chocolate Bar Battler";
			LevelQuest = 2;
			NameQuest = "ChocQuest1";
			NameMon = "Chocolate Bar Battler";
			CFrameQuest = CFrame.new(233.22836303710938, 29.876001358032227, -12201.2333984375);
			CFrameMon = CFrame.new(582.590576171875, 77.18809509277344, -12463.162109375);
		elseif MyLevel == 2350 or MyLevel <= 2374 then
			Mon = "Sweet Thief";
			LevelQuest = 1;
			NameQuest = "ChocQuest2";
			NameMon = "Sweet Thief";
			CFrameQuest = CFrame.new(150.5066375732422, 30.693693161010742, -12774.5029296875);
			CFrameMon = CFrame.new(165.1884765625, 76.05885314941406, -12600.8369140625);
		elseif MyLevel == 2375 or MyLevel <= 2399 then
			Mon = "Candy Rebel";
			LevelQuest = 2;
			NameQuest = "ChocQuest2";
			NameMon = "Candy Rebel";
			CFrameQuest = CFrame.new(150.5066375732422, 30.693693161010742, -12774.5029296875);
			CFrameMon = CFrame.new(134.86563110351562, 77.2476806640625, -12876.5478515625);
		elseif MyLevel == 2400 or MyLevel <= 2424 then
			Mon = "Candy Pirate";
			LevelQuest = 1;
			NameQuest = "CandyQuest1";
			NameMon = "Candy Pirate";
			CFrameQuest = CFrame.new(-1150.0400390625, 20.378934860229492, -14446.3349609375);
			CFrameMon = CFrame.new(-1310.5003662109375, 26.016523361206055, -14562.404296875);
		elseif MyLevel == 2425 or MyLevel <= 2449 then
			Mon = "Snow Demon";
			LevelQuest = 2;
			NameQuest = "CandyQuest1";
			NameMon = "Snow Demon";
			CFrameQuest = CFrame.new(-1150.0400390625, 20.378934860229492, -14446.3349609375);
			CFrameMon = CFrame.new(-880.2006225585938, 71.24776458740234, -14538.609375);
		elseif MyLevel == 2450 or MyLevel <= 2474 then
			Mon = "Isle Outlaw";
			LevelQuest = 1;
			NameQuest = "TikiQuest1";
			NameMon = "Isle Outlaw";
			CFrameQuest = CFrame.new(-16547.748046875, 61.13533401489258, -173.41360473632812);
			CFrameMon = CFrame.new(-16442.814453125, 116.13899993896484, -264.4637756347656);
		elseif MyLevel == 2475 or MyLevel <= 2524 then
			Mon = "Island Boy";
			LevelQuest = 2;
			NameQuest = "TikiQuest1";
			NameMon = "Island Boy";
			CFrameQuest = CFrame.new(-16547.748046875, 61.13533401489258, -173.41360473632812);
			CFrameMon = CFrame.new(-16901.26171875, 84.06756591796875, -192.88906860351562);
		elseif MyLevel == 2525 or MyLevel <= 2549 then
			Mon = "Isle Champion";
			LevelQuest = 2;
			NameQuest = "TikiQuest2";
			NameMon = "Isle Champion";
			CFrameQuest = CFrame.new(-16539.078125, 55.68632888793945, 1051.5738525390625);
			CFrameMon = CFrame.new(-16641.6796875, 235.7825469970703, 1031.282958984375);
		elseif MyLevel == 2550 or MyLevel <= 2574 then
			Mon = "Serpent Hunter";
			LevelQuest = 1;
			NameQuest = "TikiQuest3";
			NameMon = "Serpent Hunter";
			CFrameQuest = CFrame.new(-16661.890625, 105.2862319946289, 1576.69775390625);
			CFrameMon = CFrame.new(-16587.896484375, 154.21299743652344, 1533.40966796875);
		elseif MyLevel >= 2575 and MyLevel < 2600 then
			Mon = "Skull Slayer";
			LevelQuest = 2;
			NameQuest = "TikiQuest3";
			NameMon = "Skull Slayer";
			CFrameQuest = CFrame.new(-16661.890625, 105.2862319946289, 1576.69775390625);
			CFrameMon = CFrame.new(-16885.203125, 114.12911224365234, 1627.949951171875)
            elseif MyLevel >= 2600 and MyLevel < 2625 then
            Mon = "Reef Bandit"   -- from args[2] or the quest name
            LevelQuest = 1             -- from args[3]
            NameQuest = "SubmergedQuest1" -- from args[2]
            NameMon = "Reef Bandit"   -- usually same as quest name
			CFrameQuest = CFrame.new(10780.6396, -2088.4104, 9260.45312, -0.984812617, 0, 0.173621148, 0, 1, 0, -0.173621148, 0, -0.984812617);
			CFrameMon = CFrame.new(10943.0811, -2083.03516, 9177.33691, -0.998713255, -0.0461204648, 0.021090759, -0.0451571345, 0.998007238, 0.0440727882, -0.0230813865, 0.0430636741, -0.998805642)
            elseif MyLevel >= 2625 and MyLevel < 2650 then
            Mon = "Coral Pirate"   -- from args[2] or the quest name
            LevelQuest = 2             -- from args[3]
            NameQuest = "SubmergedQuest1" -- from args[2]
            NameMon = "Coral Pirate"   -- usually same as quest name
			CFrameQuest = CFrame.new(10780.6396, -2088.4104, 9260.45312, -0.984812617, 0, 0.173621148, 0, 1, 0, -0.173621148, 0, -0.984812617);
			CFrameMon = CFrame.new(10713.4434, -2092.98657, 9307.14941, 0.325602472, 7.02769976e-05, 0.945506752, -7.02769976e-05, 1, -5.01261711e-05, -0.945506752, -5.01261711e-05, 0.325602472)
            elseif MyLevel >= 2650 and MyLevel < 2675 then
            Mon = "Sea Chanter"   -- from args[2] or the quest name
            LevelQuest = 1             -- from args[3]
            NameQuest = "SubmergedQuest2" -- from args[2]
            NameMon = "Sea Chanter"  -- usually same as quest name
			CFrameQuest = CFrame.new(10880.126, -2086.25781, 10031.668, -0.609805584, 8.83985507e-09, -0.792551041, -6.20244833e-08, 1, 5.88766262e-08, 0.792551041, 8.50608615e-08, -0.609805584);
			CFrameMon = CFrame.new(10627.377, -2020.83643, 10054.4541, -0.916403234, 3.09629522e-09, 0.400256276, 7.01911196e-10, 1, -6.12872686e-09, -0.400256276, -5.33544098e-09, -0.916403234)
            elseif MyLevel >= 2675 and MyLevel < 2700 then
            Mon = "Ocean Prophet"   -- from args[2] or the quest name
            LevelQuest = 2             -- from args[3]
            NameQuest = "SubmergedQuest2" -- from args[2]
            NameMon = "Ocean Prophet" -- usually same as quest name
			CFrameQuest = CFrame.new(10880.126, -2086.25781, 10031.668, -0.609805584, 8.83985507e-09, -0.792551041, -6.20244833e-08, 1, 5.88766262e-08, 0.792551041, 8.50608615e-08, -0.609805584);
			CFrameMon = CFrame.new(11107.0244, -1949.2229, 10131.3984, -0.229952738, 1.18545593e-07, 0.973201811, 3.33937642e-08, 1, -1.13919448e-07, -0.973201811, 6.30278318e-09, -0.229952738)
            elseif MyLevel >= 2700 and MyLevel < 2725 then
            Mon = "High Disciple"   -- from args[2] or the quest name
            LevelQuest = 1             -- from args[3]
            NameQuest = "SubmergedQuest3" -- from args[2]
            NameMon = "High Disciple" -- usually same as quest name
			CFrameQuest = CFrame.new(9637.67578, -1992.50183, 9610.94238, -0.992946804, -3.94256672e-09, 0.118560724, -4.21695967e-09, 1, -2.06349782e-09, -0.118560724, -2.54890931e-09, -0.992946804);
			CFrameMon = CFrame.new(9807.25195, -1925.54163, 9672.67773, -0.986323297, 1.86164151e-08, 0.164822191, 2.07191384e-08, 1, 1.1038285e-08, -0.164822191, 1.43022918e-08, -0.986323297)
            elseif MyLevel >= 2725 and MyLevel < 2725 then
            Mon = "Grand Devotee"   -- from args[2] or the quest name
            LevelQuest = 2             -- from args[3]
            NameQuest = "SubmergedQuest3" -- from args[2]
            NameMon = "Grand Devotee" -- usually same as quest name
			CFrameQuest = CFrame.new(9637.67578, -1992.50183, 9610.94238, -0.992946804, -3.94256672e-09, 0.118560724, -4.21695967e-09, 1, -2.06349782e-09, -0.118560724, -2.54890931e-09, -0.992946804);
			CFrameMon = CFrame.new(9614.51367, -1930.08435, 9923.33691, 0.375523955, 0.232787117, -0.897101939, 3.69007503e-05, 0.967939377, 0.251184016, 0.926812708, -0.0943587124, 0.363475829)
		end;
	end;
end;




--// Farming loop
local function FarmQuest()
    while _G.AutoFarmLevel do
        task.wait(0.1)
        pcall(function()
            CheckQuest()
            local hrp = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
            if not hrp then return end

            local questGui = LocalPlayer.PlayerGui.Main.Quest
            local questTitle = questGui.Container.QuestTitle.Title.Text

            -- Abandon wrong quest
            if not string.find(questTitle, NameMon) then
                ReplicatedStorage.Remotes.CommF_:InvokeServer("AbandonQuest")
            end

            -- If no quest, go take it
            if not questGui.Visible then
                topos(CFrameQuest)
                if (hrp.Position - CFrameQuest.Position).Magnitude <= 5 then
                    ReplicatedStorage.Remotes.CommF_:InvokeServer("StartQuest", NameQuest, LevelQuest)
                end
            else
                -- Farm mobs
                local enemies = {}
                for _, v in pairs(workspace.Enemies:GetChildren()) do
                    if v.Name == Mon and v:FindFirstChild("HumanoidRootPart") and v:FindFirstChild("Humanoid") and v.Humanoid.Health > 0 then
                        table.insert(enemies, v)
                    end
                end
 if #enemies > 0 then
    local hrpPos = hrp.Position
    for _, mob in pairs(enemies) do
        if mob:FindFirstChild("HumanoidRootPart") and mob:FindFirstChild("Humanoid") then
            -- only bring mobs if they are within 250 studs
            if (mob.HumanoidRootPart.Position - hrpPos).Magnitude <= 130 then
                mob.HumanoidRootPart.CanCollide = false
                mob.Humanoid.WalkSpeed = 0
                mob.Humanoid.JumpPower = 0
                mob.HumanoidRootPart.Size = Vector3.new(1,1,1)
                mob.HumanoidRootPart.CFrame = hrp.CFrame * CFrame.new(0,0,-5)
                if mob:FindFirstChild("Head") then
                    mob.Head.CanCollide = false
                end
            end
        end
    end

    local target = enemies[1]
    repeat
        RunService.Heartbeat:Wait()
        EquipWeapon(_G.Settings.Main["Selected Weapon"])
        AutoHaki()

        -- keep player floating 30 studs above the cluster
        local mobPos = target.HumanoidRootPart.Position
        topos(CFrame.new(mobPos.X, mobPos.Y + 50, mobPos.Z))

    until not _G.AutoFarmLevel or not target.Parent or target.Humanoid.Health <= 0 or not questGui.Visible
else
    topos(CFrameMon)
    UnEquipWeapon(_G.Settings.Main["Selected Weapon"])
end
            end
        end)
    end
end

--// WindUI Toggle
Tabs.FarmTab:Toggle({
    Title = "Auto Farm Level Quest",
    Default = false,
    Callback = function(value)
        _G.AutoFarmLevel = value
        if value then
            WindUI:Notify({Title = "Auto Farm", Content = "Level Quest Enabled", Duration = 3})
            task.spawn(FarmQuest)
        else
            WindUI:Notify({Title = "Auto Farm", Content = "Level Quest Disabled", Duration = 3})
        end
    end
})



Tabs.FarmTab:Toggle({
    Title = "Auto Farm Chest",
    Value = false,
    Callback = function(value)
        _G.AutoChestFarm = value

        if value then
            -- Auto Chest Collector (Speed-based Tween System)
            -- Max speed = 350 studs/second
            -- Goes to nearest chest first and only if TouchInterest exists

            local Players = game:GetService("Players")
            local TweenService = game:GetService("TweenService")
            local LocalPlayer = Players.LocalPlayer
            local Character = LocalPlayer.Character or LocalPlayer.CharacterAdded:Wait()
            local HumanoidRootPart = Character:WaitForChild("HumanoidRootPart")

            local MAX_SPEED = 350 -- studs/sec

            -- find all chest parts that still have TouchInterest
            local function getAllChests()
                local chests = {}
                for _, obj in ipairs(workspace:GetDescendants()) do
                    if obj:IsA("TouchTransmitter") and obj.Parent and obj.Parent:IsA("BasePart") then
                        if string.lower(obj.Parent.Name):find("chest") then
                            table.insert(chests, obj.Parent)
                        end
                    end
                end
                return chests
            end

            -- sort chests by nearest distance
            local function getNearestChests()
                local chests = getAllChests()
                table.sort(chests, function(a, b)
                    return (HumanoidRootPart.Position - a.Position).Magnitude < (HumanoidRootPart.Position - b.Position).Magnitude
                end)
                return chests
            end

            -- tween to target part using speed-based timing
            local function tweenTo(part)
                local distance = (HumanoidRootPart.Position - part.Position).Magnitude
                local travelTime = distance / MAX_SPEED -- time = distance ÷ speed
                if travelTime < 0.05 then travelTime = 0.05 end -- avoid instant snap
                local tween = TweenService:Create(
                    HumanoidRootPart,
                    TweenInfo.new(travelTime, Enum.EasingStyle.Linear),
                    {CFrame = part.CFrame + Vector3.new(0, 5, 0)}
                )
                tween:Play()
                tween.Completed:Wait()
            end

            -- fire TouchInterest to simulate touching
            local function fireTouch(part)
                local touch = part:FindFirstChildOfClass("TouchTransmitter")
                if touch then
                    firetouchinterest(HumanoidRootPart, part, 0)
                    task.wait()
                    firetouchinterest(HumanoidRootPart, part, 1)
                end
            end

            -- main loop
            task.spawn(function()
                while _G.AutoChestFarm do
                    local chests = getNearestChests()
                    for _, chest in ipairs(chests) do
                        if not _G.AutoChestFarm then break end -- stop immediately if toggled off
                        if chest:FindFirstChildOfClass("TouchTransmitter") then
                            pcall(function()
                                tweenTo(chest)
                                task.wait(0.1)
                                fireTouch(chest)
                                task.wait(0.2)
                            end)
                        end
                    end
                    task.wait(0.2)
                end
            end)
        end
    end
})
Tabs.FarmTab:Button({
    Title = "Redeem All Codes",
    Callback = function()
        local x2Codes = {
            "KITTGAMING",
            "ENYU_IS_PRO",
            "FUDD10",
            "BIGNEWS",
            "THEGREATACE",
            "SUB2GAMERROBOT_EXP1",
            "STRAWHATMAIME",
            "SUB2OFFICIALNOOBIE",
            "SUB2NOOBMASTER123",
            "SUB2DAIGROCK",
            "AXIORE",
            "TANTAIGAMIMG",
            "STRAWHATMAINE",
            "JCWK",
            "FUDD10_V2",
            "SUB2FER999",
            "MAGICBIS",
            "TY_FOR_WATCHING",
            "STARCODEHEO"
        }

        local function RedeemCode(code)
            local success, err = pcall(function()
                game:GetService("ReplicatedStorage").Remotes.Redeem:InvokeServer(code)
            end)
            if success then
                WindUI:Notify({
                    Title = "Code Redeemed",
                    Content = "✅ " .. code,
                    Duration = 3
                })
            else
                WindUI:Notify({
                    Title = "Code Failed",
                    Content = "❌ " .. code,
                    Duration = 3
                })
            end
        end

        task.spawn(function()
            for _, code in ipairs(x2Codes) do
                RedeemCode(code)
                task.wait(0.3)
            end
        end)
    end
})


if World3 then
    local RunService = game:GetService("RunService")
    local ReplicatedStorage = game:GetService("ReplicatedStorage")
    local TweenService = game:GetService("TweenService")
    local Players = game:GetService("Players")
    local LocalPlayer = Players.LocalPlayer
    local Enemies = workspace.Enemies

    local HoverOffset = 50 -- studs above mobs
    local PirateRaidPos = CFrame.new(-5515.08301, 343.112762, -3013.25171, 0.0679906458, 0, -0.997685969, 0, 1, 0, 0.997685969, 0, 0.0679906458)

    --// Utility
    function topos(cf)
        local hrp = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
        if not hrp then return end
        hrp.CFrame = cf
    end

    function AutoHaki()
        if not LocalPlayer.Character:FindFirstChild("HasBuso") then
            ReplicatedStorage.Remotes.CommF_:InvokeServer("Buso")
        end
    end

    function EquipMelee()
        if LocalPlayer.Backpack:FindFirstChild("Melee") then
            LocalPlayer.Character.Humanoid:EquipTool(LocalPlayer.Backpack["Melee"])
        end
    end

    function UnEquipMelee()
        if LocalPlayer.Character:FindFirstChild("Melee") then
            LocalPlayer.Character:FindFirstChild("Melee").Parent = LocalPlayer.Backpack
        end
    end

    local function getPirateRaidEnemy()
        for _, v in pairs(Enemies:GetChildren()) do
            if v:FindFirstChild("Humanoid") and v:FindFirstChild("HumanoidRootPart") and v.Humanoid.Health > 0 then
                if (PirateRaidPos.Position - v.HumanoidRootPart.Position).Magnitude <= 2000 then
                    return v
                end
            end
        end
        return nil
    end

    -------------------------------
    -- Auto Pirate Raid (WindUI)
    -------------------------------
    Tabs.FarmTab:Toggle({
        Title = "Auto Pirate Raid",
        Callback = function(v) _G.AutoPirateRaid = v end
    })

    spawn(function()
        while task.wait() do
            if _G.AutoPirateRaid then
                pcall(function()
                    local target = getPirateRaidEnemy()
                    if target then
                        repeat
                            RunService.Heartbeat:Wait()
                            AutoHaki()
                            EquipMelee()
                            Attack()

                            target.HumanoidRootPart.CanCollide = false
                            target.Humanoid.WalkSpeed = 0
                            target.Humanoid.JumpPower = 0
                            target.HumanoidRootPart.Size = Vector3.new(1,1,1)

                            local mobPos = target.HumanoidRootPart.Position
                            topos(CFrame.new(mobPos.X, mobPos.Y + HoverOffset, mobPos.Z))

                        until not _G.AutoPirateRaid or not target.Parent or target.Humanoid.Health <= 0
                    else
                        topos(PirateRaidPos)
                        UnEquipMelee()
                    end
                end)
            end
        end
    end)
end




if World1 then
	BossList = {
		"The Gorilla King",
		"Bobby",
		"Yeti",
		"Mob Leader",
		"Vice Admiral",
		"Warden",
		"Chief Warden",
		"Swan",
		"Magma Admiral",
		"Fishman Lord",
		"Wysper",
		"Thunder God",
		"Cyborg",
		"Saber Expert"
	};
elseif World2 then
	BossList = {
		"Diamond",
		"Jeremy",
		"Fajita",
		"Don Swan",
		"Smoke Admiral",
		"Cursed Captain",
		"Darkbeard",
		"Order",
		"Awakened Ice Admiral",
		"Tide Keeper"
	};
elseif World3 then
	BossList = {
		"Stone",
		"Island Empress",
		"Kilo Admiral",
		"Captain Elephant",
		"Beautiful Pirate",
		"rip_indra True Form",
		"Longma",
		"Soul Reaper",
		"Cake Queen"
	};
end;
local selectedBoss = BossList[1]
_G.AutoFarmBoss = false
_G.AutoFarmAllBosses = false

--// Dropdown: Select Boss
Tabs.FarmTab:Dropdown({
    Title = "Select Boss To Kill",
    Values = BossList,
    Value = selectedBoss,
    Multi = false,
    AllowNone = false,
    Callback = function(option)
        selectedBoss = option
        WindUI:Notify({
            Title = "Boss Selected",
            Content = "Now farming: " .. option,
            Duration = 3
        })
    end,
})

--// Orbit helper
local orbitAngle = 0
local function OrbitPosition(centerPos, radius, height)
    orbitAngle = orbitAngle + math.rad(8) -- orbit speed
    local x = centerPos.X + math.cos(orbitAngle) * radius
    local z = centerPos.Z + math.sin(orbitAngle) * radius
    return CFrame.new(x, centerPos.Y + height, z)
end

--// Function to farm single boss
local function FarmBoss(bossName)
    while _G.AutoFarmBoss do
        task.wait(0.2)
        pcall(function()
            local hrp = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
            if not hrp then return end

            local boss
            for _, v in pairs(workspace.Enemies:GetChildren()) do
                if string.find(v.Name, bossName) and v:FindFirstChild("HumanoidRootPart") and v.Humanoid.Health > 0 then
                    boss = v
                    break
                end
            end

            if boss then
                boss.HumanoidRootPart.CanCollide = false
                boss.Humanoid.WalkSpeed = 0
                boss.Humanoid.JumpPower = 0
                boss.HumanoidRootPart.Size = Vector3.new(1,1,1)
                boss.HumanoidRootPart.CFrame = hrp.CFrame * CFrame.new(0,0,-5)

                repeat
                    RunService.Heartbeat:Wait()
                    EquipWeapon(_G.Settings.Main["Selected Weapon"])
                    AutoHaki()
                    local orbitCFrame = OrbitPosition(boss.HumanoidRootPart.Position, 20, 30)
                    topos(orbitCFrame)
                until not _G.AutoFarmBoss or not boss.Parent or boss.Humanoid.Health <= 0
            else
                WindUI:Notify({
                    Title = "Boss Farm",
                    Content = "Selected Boss is Already dead!",
                    Duration = 3
                })
                task.wait(5) -- wait before checking again
            end
        end)
    end
end

--// Function to farm all bosses
local function FarmAllBosses()
    while _G.AutoFarmAllBosses do
        task.wait(0.2)
        local anyAlive = false
        pcall(function()
            local hrp = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
            if not hrp then return end

            for _, v in pairs(workspace.Enemies:GetChildren()) do
                if not _G.AutoFarmAllBosses then break end
                for _, bossName in ipairs(BossList) do
                    if string.find(v.Name, bossName) and v:FindFirstChild("HumanoidRootPart") and v.Humanoid.Health > 0 then
                        anyAlive = true
                        v.HumanoidRootPart.CanCollide = false
                        v.Humanoid.WalkSpeed = 0
                        v.Humanoid.JumpPower = 0
                        v.HumanoidRootPart.Size = Vector3.new(1,1,1)
                        v.HumanoidRootPart.CFrame = hrp.CFrame * CFrame.new(0,0,-5)

                        repeat
                            RunService.Heartbeat:Wait()
                            EquipWeapon(_G.Settings.Main["Selected Weapon"])
                            AutoHaki()
                            local orbitCFrame = OrbitPosition(v.HumanoidRootPart.Position, 10, 50)
                            topos(orbitCFrame)
                            if _G.FastAttack and rz_FastAttack then
                                rz_FastAttack:BladeHits()
                            end
                        until not _G.AutoFarmAllBosses or not v.Parent or v.Humanoid.Health <= 0
                    end
                end
            end
        end)

        if not anyAlive then
            WindUI:Notify({
                Title = "Boss Farm",
                Content = " All bosses are dead!",
                Duration = 3
            })
            task.wait(5)
        end
    end
end

--// Toggle: Auto Farm Selected Boss
Tabs.FarmTab:Toggle({
    Title = "Auto Farm Selected Boss",
    Default = false,
    Callback = function(value)
        _G.AutoFarmBoss = value
        if value then
            WindUI:Notify({Title = "Boss Farm", Content = "Farming " .. selectedBoss, Duration = 3})
            task.spawn(function() FarmBoss(selectedBoss) end)
        else
            WindUI:Notify({Title = "Boss Farm", Content = "Stopped", Duration = 3})
        end
    end
})

--// Toggle: Auto Farm All Bosses
Tabs.FarmTab:Toggle({
    Title = "Auto Farm All Bosses",
    Default = false,
    Callback = function(value)
        _G.AutoFarmAllBosses = value
        if value then
            WindUI:Notify({Title = "Boss Farm", Content = "Farming ALL bosses", Duration = 3})
            task.spawn(FarmAllBosses)
        else
            WindUI:Notify({Title = "Boss Farm", Content = "Stopped", Duration = 3})
        end
    end
})
if World3 then
    Tabs.FarmTab:Section({ Title = "Elite Hunter", Icon = "skull" })

    -- Paragraph status
    local EliteParagraph = Tabs.FarmTab:Paragraph({
        Title = "Elite Status",
        Icon = "alert-triangle",
        Desc = "Checking..."
    })

    -- Status updater
    task.spawn(function()
        while task.wait(0.5) do
            pcall(function()
                if game.ReplicatedStorage:FindFirstChild("Diablo")
                or game.ReplicatedStorage:FindFirstChild("Deandre")
                or game.ReplicatedStorage:FindFirstChild("Urban")
                or workspace.Enemies:FindFirstChild("Diablo")
                or workspace.Enemies:FindFirstChild("Deandre")
                or workspace.Enemies:FindFirstChild("Urban") then
                    EliteParagraph:Set({ Desc = "✅ Elite Spawned!" })
                else
                    EliteParagraph:Set({ Desc = "❌ Elite Not Spawned" })
                end
            end)
        end
    end)

    -- Pure toggles (no defaults/settings)
    Tabs.FarmTab:Toggle({
        Title = "Auto Elite Hunter",
        Callback = function(value) _G.AutoEliteHunter = value end
    })

    Tabs.FarmTab:Toggle({
        Title = "Auto Elite Hunter Hop",
        Callback = function(value) _G.AutoEliteHop = value end
    })

    -- Hop system
    task.spawn(function()
        while task.wait(0.5) do
            pcall(function()
                if _G.AutoEliteHop and _G.AutoEliteHunter then
                    if not (workspace.Enemies:FindFirstChild("Diablo")
                    or workspace.Enemies:FindFirstChild("Deandre")
                    or workspace.Enemies:FindFirstChild("Urban")) then
                        Hop()
                    end
                end
            end)
        end
    end)

    -- Check Progress button
    Tabs.FarmTab:Button({
        Title = "Check Progress",
        Callback = function()
            local progress = game.ReplicatedStorage.Remotes.CommF_:InvokeServer("EliteHunter", "Progress")
            WindUI:Notify({
                Title = "Elite Progress",
                Content = "Progress: " .. tostring(progress),
                Duration = 3
            })
        end
    })

    -- Farming loop
    local EliteNPC = CFrame.new(-5418.892578125, 313.74130249023, -2826.2260742188)
    task.spawn(function()
        while task.wait(0.2) do
            if _G.AutoEliteHunter and World3 then
                pcall(function()
                    local plr = game.Players.LocalPlayer
                    local questGui = plr.PlayerGui.Main.Quest
                    local questTitle = questGui.Container.QuestTitle.Title.Text

                    if workspace.Enemies:FindFirstChild("Diablo")
                    or workspace.Enemies:FindFirstChild("Deandre")
                    or workspace.Enemies:FindFirstChild("Urban") then
                        -- No quest → take quest
                        if not questGui.Visible then
                            topos(EliteNPC)
                            if (EliteNPC.Position - plr.Character.HumanoidRootPart.Position).Magnitude <= 5 then
                                game.ReplicatedStorage.Remotes.CommF_:InvokeServer("EliteHunter")
                            end
                        -- Has quest → fight elite
                        elseif questGui.Visible then
                            if string.find(questTitle, "Diablo")
                            or string.find(questTitle, "Deandre")
                            or string.find(questTitle, "Urban") then
                                for _, v in pairs(workspace.Enemies:GetChildren()) do
                                    if (v.Name == "Diablo" or v.Name == "Deandre" or v.Name == "Urban")
                                    and v:FindFirstChild("Humanoid")
                                    and v:FindFirstChild("HumanoidRootPart")
                                    and v.Humanoid.Health > 0 then
                                        repeat
                                            RunService.Heartbeat:Wait()
                                            AutoHaki()
                                            EquipWeapon("Melee") -- pick your main weapon here
                                            v.HumanoidRootPart.CanCollide = false
                                            v.Humanoid.WalkSpeed = 0
                                            v.HumanoidRootPart.Size = Vector3.new(1,1,1)
                                            topos(v.HumanoidRootPart.CFrame * Pos)
                                            if _G.FastAttack and rz_FastAttack then
                                                rz_FastAttack:BladeHits()
                                            else
                                                Attack()
                                            end
                                        until not _G.AutoEliteHunter or v.Humanoid.Health <= 0 or not v.Parent
                                    end
                                end
                            end
                        end
                    end
                end)
            end
        end
    end)
end

if World3 then
    local RunService = game:GetService("RunService")
    local ReplicatedStorage = game:GetService("ReplicatedStorage")
    local TweenService = game:GetService("TweenService")
    local Players = game:GetService("Players")
    local LocalPlayer = Players.LocalPlayer
    local Character = LocalPlayer.Character or LocalPlayer.CharacterAdded:Wait()
    local HumanoidRootPart = Character:WaitForChild("HumanoidRootPart")
    local Enemies = workspace:FindFirstChild("Enemies")

    local HoverOffset = CFrame.new(0, 50, 0) -- hover 50 studs above mobs
    local BringMobDistance = 300 -- distance to bring mobs near target
    local BonePos = CFrame.new(-9506.234, 172.1306, 6117.077)
    local BoneQuestPos = CFrame.new(-9516.993, 172.0171, 6078.4653)
    local CurrentTarget

    -- -------------------------------
    -- Bring mobs (from your working script)
    -- -------------------------------
    spawn(function()
        while task.wait() do
            if CurrentTarget and CurrentTarget:FindFirstChild("HumanoidRootPart") then
                local pos = CurrentTarget.HumanoidRootPart.CFrame
                for _, v in pairs(Enemies:GetChildren()) do
                    if v:FindFirstChild("HumanoidRootPart") and v:FindFirstChild("Humanoid") and v.Humanoid.Health > 0 then
                        if (v.HumanoidRootPart.Position - pos.Position).Magnitude <= BringMobDistance then
                            v.HumanoidRootPart.CFrame = pos
                            v.HumanoidRootPart.Size = Vector3.new(1, 1, 1)
                            v.Humanoid.WalkSpeed = 0
                            v.Humanoid.JumpPower = 0
                            v.HumanoidRootPart.CanCollide = false
                            if v:FindFirstChild("Head") then
                                v.Head.CanCollide = false
                            end
                        end
                    end
                end
            end
        end
    end)

    -- -------------------------------
    -- Tween system (from chest farm)


    -- -------------------------------
    -- Auto Haki / Equip
    -- -------------------------------

    local function EquipMelee()
        if LocalPlayer.Backpack:FindFirstChild("Melee") then
            Character.Humanoid:EquipTool(LocalPlayer.Backpack["Melee"])
        end
    end
    local function UnEquipMelee()
        if Character:FindFirstChild("Melee") then
            Character.Melee.Parent = LocalPlayer.Backpack
        end
    end

    -- -------------------------------
    -- WindUI
    -- -------------------------------
    Tabs.FarmTab:Section({ Title = "Bone Farm", Icon = "bone" })

    local BoneModes = { "Quest", "No Quest" }
    local SelectedBoneMode = "No Quest"

    Tabs.FarmTab:Dropdown({
        Title = "Choose Mode",
        Values = BoneModes,
        Callback = function(value)
            SelectedBoneMode = value
            WindUI:Notify({ Title = "Bone Farm", Content = "Mode: " .. value, Duration = 3 })
        end
    })

    local BonesParagraph = Tabs.FarmTab:Paragraph({ Title = "Bones Owned", Icon = "circle-dot", Desc = "Checking..." })
    task.spawn(function()
        while task.wait() do
            pcall(function()
                local Bones = GetCountMaterials("Bones")
                BonesParagraph:SetDesc("Bones Owned: " .. tostring(Bones))
            end)
        end
    end)

    Tabs.FarmTab:Toggle({ Title = "Auto Farm Bone", Callback = function(v) _G.AutoBoneFarm = v end })
    Tabs.FarmTab:Toggle({ Title = "Auto Random Surprise", Callback = function(v) _G.AutoRandomSurprise = v end })

    -- -------------------------------
    -- Farm target (hover + tween)
    -- -------------------------------
    local function FarmTarget(target)
        if not target or not target:FindFirstChild("HumanoidRootPart") then return end
        CurrentTarget = target
        local targetCFrame = target.HumanoidRootPart.CFrame + Vector3.new(0, 50, 0) -- hover 50 studs above
        topos(targetCFrame)
        repeat
            RunService.Heartbeat:Wait()
            EquipMelee()
            Attack()
        until not _G.AutoBoneFarm or not target.Parent or target.Humanoid.Health <= 0
    end

    -- -------------------------------
    -- Auto Bone Farm Loop
    -- -------------------------------

  -- -------------------------------
-- Auto Bone Farm Loop
-- -------------------------------
spawn(function()
    while task.wait(0.2) do
        if _G.AutoBoneFarm then
            pcall(function()
                local target = nil

                -- Check if Haunted Castle exists in workspace.Map
                local hauntedCastle = workspace:FindFirstChild("Map") and workspace.Map:FindFirstChild("Haunted Castle")
                if not hauntedCastle then
				
                    topos(CFrame.new(-9514.83594, 147.241074, 5786.89453))
                    task.wait()
                    -- After reaching fallback, try to find any target
                    for _, v in pairs(Enemies:GetChildren()) do
                        if table.find({"Reborn Skeleton","Living Zombie","Demonic Soul","Posessed Mummy"}, v.Name) then
                            if v:FindFirstChild("Humanoid") and v.Humanoid.Health > 0 then
                                target = v
                                break
                            end
                        end
                    end
                else
                    -- Quest mode
                    if SelectedBoneMode == "Quest" then
                        local questGui = LocalPlayer.PlayerGui.Main.Quest
                        if not questGui.Visible or not string.find(questGui.Container.QuestTitle.Title.Text, "Demonic Soul") then
                            topos(BoneQuestPos)
                            if (BoneQuestPos.Position - HumanoidRootPart.Position).Magnitude <= 3 then
                                ReplicatedStorage.Remotes.CommF_:InvokeServer("StartQuest", "HauntedQuest2", 1)
                            end
                        end
                    end

                    -- Find target for both Quest and No Quest mode
                    for _, v in pairs(Enemies:GetChildren()) do
                        if table.find({"Reborn Skeleton","Living Zombie","Demonic Soul","Posessed Mummy"}, v.Name) then
                            if v:FindFirstChild("Humanoid") and v.Humanoid.Health > 0 then
                                target = v
                                break
                            end
                        end
                    end
                end

                if target then
                    FarmTarget(target)
                else
                    topos(BonePos)
                    UnEquipMelee()
                end
            end)
        end
    end
end)


    -- -------------------------------
    -- Auto Random Surprise
    -- -------------------------------
    spawn(function()
        while task.wait(2) do
            if _G.AutoRandomSurprise then
                ReplicatedStorage.Remotes.CommF_:InvokeServer("Bones", "Buy", 1, 1)
            end
        end
    end)
end



    -- -------------------------------
    -- Auto Random Surprise
    -- -------------------------------
    spawn(function()
        while task.wait() do
            if _G.AutoRandomSurprise then
                ReplicatedStorage.Remotes.CommF_:InvokeServer("Bones", "Buy", 1, 1)
            end
        end
    end)






if World3 then
local Players = game:GetService("Players")
local LocalPlayer = Players.LocalPlayer
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")
local Workspace = game:GetService("Workspace")

local Enemies = Workspace:FindFirstChild("Enemies")
local HoverOffset = CFrame.new(0,50,0)
local FallbackPos = CFrame.new(-2091.9119, 70.0088, -12142.8359)
local BringMobDistance = 300
local CurrentTarget = nil

-- -----------------------------
-- WindUI paragraph for Cake Prince status
-- -----------------------------
local CakePrinceStatus = Tabs.FarmTab:Paragraph({
    Title = "Cake Prince Status",
    Icon = "cake",
    Desc = "Checking..."
})

-- Update Cake Prince status
task.spawn(function()
    while task.wait() do
        pcall(function()
            local status = ReplicatedStorage.Remotes.CommF_:InvokeServer("CakePrinceSpawner")
            local len = string.len(status)
            local remaining
            if len == 88 then
                remaining = string.sub(status,39,41)
            elseif len == 87 then
                remaining = string.sub(status,39,40)
            elseif len == 86 then
                remaining = string.sub(status,39,39)
            end

            if remaining then
                CakePrinceStatus:SetDesc("🍰 Remaining: "..remaining)
            else
                CakePrinceStatus:SetDesc("✅ Spawned!")
            end
        end)
    end
end)

-- References
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local LocalPlayer = Players.LocalPlayer
local Enemies = Workspace:WaitForChild("Enemies")

-- Config
local HoverOffset = CFrame.new(0, 50, 0)
local BringMobDistance = 300
local FallbackPos = CFrame.new(-2091.91, 70, -12142.83)
local Pos = CFrame.new(0,0,0) -- replace if you use a custom offset

-- Auto Haki
local function AutoHaki()
    if LocalPlayer.Character and not LocalPlayer.Character:FindFirstChild("HasBuso") then
        pcall(function()
            ReplicatedStorage.Remotes.CommF_:InvokeServer("Buso")
        end)
    end
end

-- Equip / Unequip Melee
local function EquipMelee()
    local melee = LocalPlayer.Backpack:FindFirstChild("Melee")
    if melee and LocalPlayer.Character then
        LocalPlayer.Character.Humanoid:EquipTool(melee)
    end
end
local function UnEquipMelee()
    local melee = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("Melee")
    if melee then
        melee.Parent = LocalPlayer.Backpack
    end
end


task.spawn(function()
    while task.wait() do
        if CurrentTarget and CurrentTarget:FindFirstChild("HumanoidRootPart") then
            local pos = CurrentTarget.HumanoidRootPart.CFrame
            for _, v in pairs(Enemies:GetChildren()) do
                if v:FindFirstChild("HumanoidRootPart") and v:FindFirstChild("Humanoid") and v.Humanoid.Health > 0 then
                    if (v.HumanoidRootPart.Position - pos.Position).Magnitude <= BringMobDistance then
                        v.HumanoidRootPart.CFrame = pos
                        v.HumanoidRootPart.Size = Vector3.new(1,1,1)
                        v.Humanoid.WalkSpeed = 0
                        v.Humanoid.JumpPower = 0
                        v.HumanoidRootPart.CanCollide = false
                        if v:FindFirstChild("Head") then
                            v.Head.CanCollide = false
                        end
                    end
                end
            end
        end
    end
end)


local function GetNearestEnemy()
    local nearest, shortest = nil, math.huge
    for _, enemy in pairs(Enemies:GetChildren()) do
        local hrp = enemy:FindFirstChild("HumanoidRootPart")
        local humanoid = enemy:FindFirstChild("Humanoid")
        if hrp and humanoid and humanoid.Health > 0 then
            if table.find({"Cookie Crafter","Cake Guard","Baking Staff","Head Baker","Cake Prince"}, enemy.Name) then
                local dist = (LocalPlayer.Character.HumanoidRootPart.Position - hrp.Position).Magnitude
                if dist < shortest then
                    nearest, shortest = enemy, dist
                end
            end
        end
    end
    return nearest
end

-- Farm target
local function FarmTarget(target)
    if not target or not target:FindFirstChild("HumanoidRootPart") then return end
    CurrentTarget = target

    while _G.AutoKatakuri and target.Parent and target:FindFirstChild("Humanoid") and target.Humanoid.Health > 0 do
        RunService.Heartbeat:Wait()
        AutoHaki()
        EquipMelee()

        -- Use topos() instead of Tween
        topos(target.HumanoidRootPart.CFrame * HoverOffset)

        -- Attack while hovering
        pcall(function()
            ReplicatedStorage.Remotes.CommF_:InvokeServer("Attack")
        end)
    end

    UnEquipMelee()
end

-- -----------------------------
-- WindUI Toggles
Tabs.FarmTab:Toggle({
    Title = "Auto Katakuri (Farm + Boss)",
    Callback = function(value) _G.AutoKatakuri = value end
})
Tabs.FarmTab:Toggle({
    Title = "Auto Spawn Cake Prince",
    Callback = function(value) _G.AutoSpawnCakePrince = value end
})
Tabs.FarmTab:Toggle({
    Title = "Auto Kill Cake Prince Only",
    Callback = function(value) _G.AutoKillCakePrince = value end
})

-- -----------------------------
-- Main AutoKatakuri Loop
task.spawn(function()
    while task.wait() do
        if _G.AutoKatakuri then
            pcall(function()
                local HRP = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
                if not HRP then return end

                local Map = Workspace:FindFirstChild("Map")
                local CakeLoaf = Map and Map:FindFirstChild("CakeLoaf")
                if not CakeLoaf then
                    topos(FallbackPos)
                    task.wait(0.5)
                end

                local target = GetNearestEnemy()
                if target then
                    FarmTarget(target)
                else
                    topos(FallbackPos)
                    UnEquipMelee()
                end
            end)
        end
    end
end)

-- -----------------------------
-- Auto Spawn Cake Prince
-- -----------------------------
task.spawn(function()
    while task.wait() do
        if _G.AutoSpawnCakePrince then
            pcall(function()
                ReplicatedStorage.Remotes.CommF_:InvokeServer("CakePrinceSpawner", true)
            end)
        end
    end
end)

-- -----------------------------
-- Auto Kill Cake Prince Only
-- -----------------------------
task.spawn(function()
    while task.wait() do
        if _G.AutoKillCakePrince then
            pcall(function()
                local target = Enemies and Enemies:FindFirstChild("Cake Prince")
                if target then
                    CurrentTarget = target
                    FarmTarget(target)
                    if target:FindFirstChild("Humanoid") and target.Humanoid:FindFirstChild("Animator") then
                        target.Humanoid.Animator:Destroy()
                    end
                else
                    topos(FallbackPos)
                    UnEquipMelee()
                end
            end)
        end
    end
end)




if World2 then
    local RunService = game:GetService("RunService")
    local Players = game:GetService("Players")
    local LocalPlayer = Players.LocalPlayer
    local ReplicatedStorage = game:GetService("ReplicatedStorage")

    -- Physics-bypass movement function (goes through walls)
    local function MoveToPosition(targetCFrame, speed)
        speed = speed or 350
        local hrp = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
        if not hrp then return end

        local oldCollide = {}
        for _, part in pairs(LocalPlayer.Character:GetChildren()) do
            if part:IsA("BasePart") then
                oldCollide[part] = part.CanCollide
                part.CanCollide = false
            end
        end

        local direction = (targetCFrame.Position - hrp.Position)
        local distance = direction.Magnitude
        direction = direction.Unit

        while distance > 1 and hrp.Parent do
            local dt = RunService.Heartbeat:Wait()
            local move = math.min(speed * dt, distance)
            hrp.CFrame = hrp.CFrame + direction * move
            direction = (targetCFrame.Position - hrp.Position).Unit
            distance = (targetCFrame.Position - hrp.Position).Magnitude
        end

        hrp.CFrame = targetCFrame

        for part, collide in pairs(oldCollide) do
            if part and part.Parent then
                part.CanCollide = collide
            end
        end
    end

    -- Create Tab
    local RaceV4Tab = Window:Tab({ Title = "Race", Icon = "dna" })

    -- Toggles
    RaceV4Tab:Toggle({ Title = "Auto Evo Race [V2]", Callback = function(value) _G.AutoRaceV2 = value end })
    RaceV4Tab:Toggle({ Title = "Auto Evo Race [V3]", Callback = function(value) _G.AutoRaceV3 = value end })
    RaceV4Tab:Toggle({ Title = "Auto SeaBeasts", Callback = function(value) _G.AutoSeabeasts = value end })
    RaceV4Tab:Toggle({ Title = "Auto Melee Skill", Callback = function(value) _G.AutoMeleeSkill = value end })

    ------------------------------------------------------------------------
    -- Helpers
    local function CheckV3()
        local plr = LocalPlayer
        local race = plr.Data.Race.Value
        local bp, char = plr.Backpack, plr.Character
        if race == "Mink" and (bp:FindFirstChild("Agility") or char:FindFirstChild("Agility")) then return true end
        if race == "Fishman" and (bp:FindFirstChild("Water Body") or char:FindFirstChild("Water Body")) then return true end
        if race == "Skypiea" and (bp:FindFirstChild("Heavenly Blood") or char:FindFirstChild("Heavenly Blood")) then return true end
        return false
    end

    ------------------------------------------------------------------------
    -- Auto Race V2
    task.spawn(function()
        while RunService.Heartbeat:Wait() do
            if _G.AutoRaceV2 then
                pcall(function()
                    local plr = LocalPlayer
                    if not plr.Data.Race:FindFirstChild("Evolved") then
                        local res = ReplicatedStorage.Remotes.CommF_:InvokeServer("Alchemist", "1")
                        if res == 0 then
                            local cf = CFrame.new(-2779.835, 72.966, -3574.02)
                            MoveToPosition(cf)
                            if (cf.Position - plr.Character.HumanoidRootPart.Position).Magnitude <= 4 then
                                task.wait(1.3)
                                ReplicatedStorage.Remotes.CommF_:InvokeServer("Alchemist", "2")
                            end
                        elseif res == 1 then
                            if not plr.Backpack:FindFirstChild("Flower 1") and not plr.Character:FindFirstChild("Flower 1") then
                                MoveToPosition(workspace.Flower1.CFrame)
                            elseif not plr.Backpack:FindFirstChild("Flower 2") and not plr.Character:FindFirstChild("Flower 2") then
                                MoveToPosition(workspace.Flower2.CFrame)
                            elseif not plr.Backpack:FindFirstChild("Flower 3") and not plr.Character:FindFirstChild("Flower 3") then
                                if workspace.Enemies:FindFirstChild("Zombie") then
                                    for _, v in pairs(workspace.Enemies:GetChildren()) do
                                        if v.Name == "Zombie" then
                                            repeat
                                                RunService.Heartbeat:Wait()
                                                AutoHaki()
                                                EquipWeapon("Melee")
                                                v.HumanoidRootPart.CanCollide = false
                                                v.HumanoidRootPart.Size = Vector3.new(1,1,1)
                                                MoveToPosition(v.HumanoidRootPart.CFrame)
                                                Attack()
                                            until plr.Backpack:FindFirstChild("Flower 3") or not v.Parent or v.Humanoid.Health <= 0 or not _G.AutoRaceV2
                                        end
                                    end
                                else
                                    MoveToPosition(CFrame.new(-5685.923, 48.48, -853.237))
                                end
                            end
                        elseif res == 2 then
                            ReplicatedStorage.Remotes.CommF_:InvokeServer("Alchemist", "3")
                        end
                    end
                end)
            end
        end
    end)

    ------------------------------------------------------------------------
    -- Auto Race V3
    task.spawn(function()
        while RunService.Heartbeat:Wait() do
            if _G.AutoRaceV3 then
                pcall(function()
                    local plr = LocalPlayer
                    if not plr.Data.Race:FindFirstChild("Evolved") then
                        local myRace = tostring(plr.Data.Race.Value)
                        if plr.Data.Beli.Value >= 2000000 then
                            _G.AutoKatakuri = false
                            local res = ReplicatedStorage.Remotes.CommF_:InvokeServer("Wenlocktoad", "1")
                            local cf = CFrame.new(-1990.71, 125.519, -70.576)
                            if res == 0 then
                                MoveToPosition(cf)
                                if (plr.Character.HumanoidRootPart.Position - cf.Position).Magnitude <= 5 then
                                    ReplicatedStorage.Remotes.CommF_:InvokeServer("Wenlocktoad", "2")
                                end
                            elseif res == 1 then
                                -- Add race-specific actions (similar to your original script)
                            elseif res == 2 then
                                ReplicatedStorage.Remotes.CommF_:InvokeServer("Wenlocktoad", "3")
                            end
                        end
                    end
                end)
            end
        end
    end)

    ------------------------------------------------------------------------
    -- Auto SeaBeasts
    task.spawn(function()
        while RunService.Heartbeat:Wait() do
            if _G.AutoSeabeasts then
                pcall(function()
                    if workspace:FindFirstChild("SeaBeasts") then
                        for _, v in pairs(workspace.SeaBeasts:GetChildren()) do
                            if CheckSeaBeast() then
                                repeat
                                    RunService.Heartbeat:Wait()
                                    local cf = v.HumanoidRootPart.CFrame * CFrame.new(0,200,0)
                                    MoveToPosition(cf)
                                    Skillaimbot = true
                                    AimBotSkillPosition = v.HumanoidRootPart.Position
                                until not _G.AutoSeabeasts or not v.Parent or not v:FindFirstChild("Humanoid") or v.Humanoid.Health <= 0
                                Skillaimbot = false
                            end
                        end
                    end
                end)
            end
        end
    end)

    ------------------------------------------------------------------------
    -- Auto Melee Skill
    task.spawn(function()
        while RunService.Heartbeat:Wait() do
            if _G.AutoMeleeSkill then
                pcall(function()
                    local vim = game:GetService("VirtualInputManager")
                    for _, key in ipairs({"Z","X","C","V"}) do
                        vim:SendKeyEvent(true,key,false,game)
                        task.wait()
                        vim:SendKeyEvent(false,key,false,game)
                    end
                end)
            end
        end
    end)
end
end



local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

-- Gather all raids from module
local Raidslist = {}
local RaidsModule = require(ReplicatedStorage:WaitForChild("Raids"))

for _, v in pairs(RaidsModule.raids) do
    table.insert(Raidslist, v)
end
for _, v in pairs(RaidsModule.advancedRaids) do
    table.insert(Raidslist, v)
end

local selectedRaid = Raidslist[1] or ""

-- Wind UI Dropdown
Tabs.RaidTab:Dropdown({
    Title = "Choose Raid Chip",
    Values = Raidslist,
    Value = selectedRaid,
    Multi = false,
    AllowNone = false,
    Callback = function(option)
        selectedRaid = option
        WindUI:Notify({
            Title = "Raid Selected",
            Content = "Selected chip: " .. selectedRaid,
            Duration = 3,
            Icon = "check"
        })
    end,
})

-- Button to buy & start raid
Tabs.RaidTab:Button({
    Title = "Buy & Start Raid",
    Callback = function()
        local player = Players.LocalPlayer
        local hasChip = player.Backpack:FindFirstChild("Special Microchip") 
                        or player.Character:FindFirstChild("Special Microchip")

        -- Buy chip if missing
        if not hasChip then
            if not Workspace._WorldOrigin.Locations:FindFirstChild("Island 1") then
                pcall(function()
                    ReplicatedStorage.Remotes.CommF_:InvokeServer("RaidsNpc", "Select", selectedRaid)
                end)
            end
        end

        -- Start the raid if timer is not visible
        local RaidTimer = player.PlayerGui.Main.TopHUDList:FindFirstChild("RaidTimer")
        if RaidTimer and not RaidTimer.Visible then
            if World2 then
                fireclickdetector(Workspace.Map.CircleIsland.RaidSummon2.Button.Main.ClickDetector)
            elseif World3 then
                pcall(function()
                    ReplicatedStorage.Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-5083.26, 314.60, -3175.67))
                    fireclickdetector(Workspace.Map["Boat Castle"].RaidSummon2.Button.Main.ClickDetector)
                end)
            end
        end
    end
})



local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")

-- Settings
_G.AutoNextIsland = false
_G.Settings = _G.Settings or {}
_G.Settings.Setting = _G.Settings.Setting or {}
_G.Settings.Setting["Player Tween Speed"] = 350 -- studs per second

-- Your existing NoxHub-style topos function
function topos(pos)
	task.spawn(function()
		pcall(function()
			if game.Players.LocalPlayer.Character.Humanoid.Sit == true then
				game.Players.LocalPlayer.Character.Humanoid.Sit = true;
			end;
			local player = (game:GetService("Players")).LocalPlayer;
			local character = player.Character;
			local humanoidRootPart = character.HumanoidRootPart;
			if player:DistanceFromCharacter(pos.Position) <= 50 then
				humanoidRootPart.CFrame = pos;
				if character:FindFirstChild("Root") then
					character.Root:Destroy();
					wait();
					topos(humanoidRootPart.CFrame);
					wait();
				end;
				if character:FindFirstChild("Root") then
					character.Root:Remove();
				end;
			elseif not character:FindFirstChild("Root") then
				local rootPart = Instance.new("Part", character);
				rootPart.Size = Vector3.new(1, 0.5, 1);
				rootPart.Name = "Root";
				rootPart.Anchored = true;
				rootPart.Transparency = 1;
				rootPart.CanCollide = false;
				rootPart.CFrame = humanoidRootPart.CFrame;
			end;
			local distance = (humanoidRootPart.Position - pos.Position).Magnitude;
			local tweenService = game:GetService("TweenService");
			local tweenInfo = TweenInfo.new(distance / _G.Settings.Setting["Player Tween Speed"], Enum.EasingStyle.Linear);
			local success, tweenError = pcall(function()
				local tween = tweenService:Create(character.Root, tweenInfo, {
					CFrame = pos
				});
				tween:Play();
			end);
			if _G.StopTween == true then
				tween:Cancel();
				_G.Clip = false;
			end;
			if not success then
				return tweenError;
			end;
			character.Root.CFrame = humanoidRootPart.CFrame;
			if success and character:FindFirstChild("Root") then
				pcall(function()
					local distanceFromTarget = (humanoidRootPart.Position - pos.Position).Magnitude;
					if distanceFromTarget >= 50 then
						task.spawn(function()
							pcall(function()
								if (character.Root.Position - humanoidRootPart.Position).Magnitude > 200 then
									character.Root.CFrame = humanoidRootPart.CFrame;
								else
									humanoidRootPart.CFrame = character.Root.CFrame;
								end;
							end);
						end);
					elseif distanceFromTarget >= 25 and distanceFromTarget < 40 then
						humanoidRootPart.CFrame = pos;
					elseif distanceFromTarget < 25 then
						humanoidRootPart.CFrame = pos;
					end;
				end);
			end;
			local stoppos = {};
			function stoppos:Stop()
				tween:Cancel();
			end;
			return stoppos;
		end);
	end);
end;

-- Keep HRP synced with Root
task.spawn(function()
	while task.wait() do
		pcall(function()
			game.Players.LocalPlayer.Character.HumanoidRootPart.CFrame = game.Players.LocalPlayer.Character.Root.CFrame;
			if (game.Players.LocalPlayer.Character.Root.Position - game.Players.LocalPlayer.Character.HumanoidRootPart.Position).Magnitude >= 1 then
				game.Players.LocalPlayer.Character.Root.CFrame = game.Players.LocalPlayer.Character.HumanoidRootPart.CFrame;
			end;
		end);
	end;
end);

-- Get next raid island
local function GetNextIsland()
	local Locations = Workspace:FindFirstChild("_WorldOrigin") and Workspace._WorldOrigin:FindFirstChild("Locations")
	if not Locations then return nil end
	local RaidOffset = CFrame.new(0, 35, 0)
	for i = 5, 1, -1 do
		local island = Locations:FindFirstChild("Island "..i)
		if island then
			return island.CFrame * RaidOffset
		end
	end
	return nil
end

-- Auto Next Raid Island loop
spawn(function()
	while task.wait(0.2) do
		if _G.AutoNextIsland then
			local RaidTimer = Players.LocalPlayer.PlayerGui.Main.TopHUDList:FindFirstChild("RaidTimer")
			if RaidTimer and RaidTimer.Visible then
				local nextIsland = GetNextIsland()
				if nextIsland then
					pcall(function()
						topos(nextIsland)
					end)
				end
			end
		end
	end
end)

-- UI Toggle
Tabs.RaidTab:Toggle({
	Title = "Auto Next Raid Island",
	Callback = function(value)
		_G.AutoNextIsland = value
	end
})

-- Create a global variable for toggle
_G.KillAura = false

Tabs.RaidTab:Toggle({
    Title = "Kill Aura",
    Callback = function(value)
        _G.KillAura = value
    end
})

-- Spawn a loop that runs in the background
spawn(function()
    local Workspace = game:GetService("Workspace")

    -- Function to kill all enemies in workspace.Enemies
    local function KillAllEnemies()
        local EnemiesFolder = Workspace:FindFirstChild("Enemies")
        if not EnemiesFolder then return end

        for _, enemy in pairs(EnemiesFolder:GetChildren()) do
            local humanoid = enemy:FindFirstChildOfClass("Humanoid")
            if humanoid and humanoid.Health > 0 then
                humanoid.Health = 0
            end
        end
    end

    while true do
        wait(0.2) -- check every 0.2 seconds
        if _G.KillAura then
            pcall(KillAllEnemies)
        end
    end
end)

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

-- AUTO AWAKEN
Tabs.RaidTab:Toggle({
    Title = "Auto Awaken",
    Callback = function(value)
        _G.Settings.Raid["Auto Awaken"] = value
    end
})

spawn(function()
    while task.wait(0.2) do
        if _G.Settings.Raid["Auto Awaken"] then
            pcall(function()
                ReplicatedStorage.Remotes.CommF_:InvokeServer("Awakener", "Awaken")
            end)
        end
    end
end)

-- PRICE DEVIL FRUIT SLIDER
Tabs.RaidTab:Slider({
    Title = "Price Devil Fruit",
    Value = {Min = 0, Max = 10000000, Default = 0},
    Step = 1,
    Callback = function(value)
        _G.Settings.Raid["Price Devil Fruit"] = value
    end
})

-- AUTO UNSTORE DEVIL FRUIT
Tabs.RaidTab:Toggle({
    Title = "Auto Unstore Fruit",
    Callback = function(value)
        _G.Settings.Raid["Unstore Devil Fruit"] = value
    end
})

local function GetFruitsInfo()
    local player = Players.LocalPlayer
    for _, v in pairs(player.Backpack:GetChildren()) do
        if string.find(v.Name, "Fruit") then
            return true
        end
    end
    for _, v in pairs(player.Character:GetChildren()) do
        if string.find(v.Name, "Fruit") then
            return true
        end
    end
    return false
end

spawn(function()
    while task.wait(0.2) do
        if _G.Settings.Raid["Unstore Devil Fruit"] then
            pcall(function()
                local fruitData = ReplicatedStorage.Remotes.CommF_:InvokeServer("getInventoryFruits")
                for _, fruit in pairs(fruitData) do
                    if fruit.Price < (_G.Settings.Raid["Price Devil Fruit"] or 0) then
                        if not GetFruitsInfo() then
                            ReplicatedStorage.Remotes.CommF_:InvokeServer("LoadFruit", fruit.Name)
                        end
                    end
                end
            end)
        end
    end
end)

-- AUTO DUNGEON / AUTO RAID
spawn(function()
    while task.wait(0.2) do
        if _G.Settings.Raid["Auto Dungeon"] then
            local player = Players.LocalPlayer
            local RaidTimer = player.PlayerGui.Main.TopHUDList:FindFirstChild("RaidTimer")
            local hasChip = player.Backpack:FindFirstChild("Special Microchip") 
                            or player.Character:FindFirstChild("Special Microchip")
            if RaidTimer and not RaidTimer.Visible then
                if not Workspace.Map.RaidMap:FindFirstChild("RaidIsland1") and hasChip then
                    if World2 then
                        fireclickdetector(Workspace.Map.CircleIsland.RaidSummon2.Button.Main.ClickDetector)
                    elseif World3 then
                        pcall(function()
                            ReplicatedStorage.Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-5083.26, 314.60, -3175.67))
                            fireclickdetector(Workspace.Map["Boat Castle"].RaidSummon2.Button.Main.ClickDetector)
                        end)
                    end
                end
            end
        end
    end
end)



--// Auto Random Fruit Toggle
Tabs.BringTab:Toggle({
    Title = "Auto Random Fruit",
    Callback = function(value)
        _G.Settings.Fruit["Auto Buy Random Fruit"] = value
        task.spawn(function()
            while _G.Settings.Fruit["Auto Buy Random Fruit"] do
                task.wait(0.2)
                pcall(function()
                    game:GetService("ReplicatedStorage").Remotes.CommF_:InvokeServer("Cousin", "Buy")
                end)
            end
        end)
    end
})

--// Buttons
Tabs.BringTab:Button({
    Title = "Buy Random Fruit",
    Callback = function()
        game:GetService("ReplicatedStorage").Remotes.CommF_:InvokeServer("Cousin", "Buy")
    end
})

Tabs.BringTab:Button({
    Title = "Open Devil Shop",
    Callback = function()
        game:GetService("ReplicatedStorage").Remotes.CommF_:InvokeServer("GetFruits")
        game:GetService("Players").LocalPlayer.PlayerGui.Main.FruitShop.Visible = true
    end
})
--// Auto Store Any Fruit (with notifications)
Tabs.BringTab:Toggle({
    Title = "Auto Store Fruit",
    Callback = function(value)
        _G.AutoStoreFruit = value
        task.spawn(function()
            while _G.AutoStoreFruit do
                task.wait(0.2)
                pcall(function()
                    local player = game.Players.LocalPlayer
                    for _, v in pairs(player.Backpack:GetChildren()) do
                        if string.find(v.Name, "Fruit") then
                            local fruitName = string.gsub(v.Name, " Fruit", "")
                            game.ReplicatedStorage.Remotes.CommF_:InvokeServer(
                                "StoreFruit",
                                fruitName .. "-" .. fruitName,
                                v
                            )
                            -- ✅ Notify player
                            WindUI:Notify({
                                Title = "Fruit Stored",
                                Content = fruitName .. " has been stored!",
                                Duration = 3
                            })
                        end
                    end
                end)
            end
        end)
    end
})



if World3 then
    local DragonDojoTab = Window:Tab({
        Title = "Dragon Dojo",
        Icon = "bone"
    })

    local ReplicatedStorage = game:GetService("ReplicatedStorage")
    local RunService = game:GetService("RunService")
    local Players = game:GetService("Players")
    local LocalPlayer = Players.LocalPlayer

    -- Global flags
    _G.AutoFarmBlazeEmber = false
    _G.AutoCollectBlazeEmber = false
    _G.OnBlzeQuest = false
    _G.BlazeEmberQuest = nil

    --------------------------
    -- Blaze Ember Quest Functions
    --------------------------
    local function getBlazeEmberQuest()
        local ResQuest = ReplicatedStorage.Modules.Net["RF/DragonHunter"]:InvokeServer({ Context = "Check" })
        return ResQuest and ResQuest.Text
    end

    local function getRequestQuest()
        return ReplicatedStorage.Modules.Net["RF/DragonHunter"]:InvokeServer({ Context = "RequestQuest" })
    end

    local function getIsOnQuest()
        local ResQuest = ReplicatedStorage.Modules.Net["RF/DragonHunter"]:InvokeServer({ Context = "Check" })
        if ResQuest and ResQuest.Text then
            return string.find(ResQuest.Text, "Venomous Assailant")
                or string.find(ResQuest.Text, "Hydra Enforcer")
                or string.find(ResQuest.Text, "Destroy 10 trees")
        end
        return false
    end

    local function SaveBlazeEmberQuest()
        local q = getBlazeEmberQuest()
        if not q then return end
        if string.find(q, "Venomous Assailant") then
            _G.BlazeEmberQuest = "Venomous Assailant"
        elseif string.find(q, "Hydra Enforcer") then
            _G.BlazeEmberQuest = "Hydra Enforcer"
        elseif string.find(q, "Destroy 10 trees") then
            _G.BlazeEmberQuest = "Destroy 10 trees"
        end
    end

    local function isQuestCompleted()
        for _, v in pairs(LocalPlayer.PlayerGui.Notifications:GetChildren()) do
            for _, notif in pairs(v:GetChildren()) do
                if notif:IsA("TextLabel") and (string.find(notif.Text, "Task completed!") or string.find(notif.Text, "Head back to the Dojo")) then
                    return true
                end
            end
        end
        return false
    end

    local function CollectBlazeEmber()
        local ember = workspace:FindFirstChild("EmberTemplate")
        if ember and ember:FindFirstChild("Part") and LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart") then
            LocalPlayer.Character.HumanoidRootPart.CFrame = ember.Part.CFrame
        end
    end

    --------------------------
    -- Auto Quest Loop
    --------------------------
    task.spawn(function()
        while task.wait(0.2) do
            if _G.AutoFarmBlazeEmber then
                pcall(function()
                    if not _G.OnBlzeQuest and not getIsOnQuest() then
                        topos(CFrame.new(5864.86377, 1209.55066, 812.775024)) -- Dragon Hunter NPC
                        getRequestQuest()
                    end
                    SaveBlazeEmberQuest()
                    _G.OnBlzeQuest = true
                end)
            end
        end
    end)

    task.spawn(function()
        while task.wait(0.2) do
            if isQuestCompleted() then
                _G.OnBlzeQuest = false
            end
        end
    end)

    --------------------------
    -- Auto Kill Functions
    --------------------------
    local function autoKill(enemyName, fallbackPos)
        local enemy = workspace.Enemies:FindFirstChild(enemyName)
        if not enemy then
            topos(fallbackPos)
        else
            repeat
                RunService.Heartbeat:Wait()
                AutoHaki()
                EquipWeapon("Melee") -- change if needed
                enemy.HumanoidRootPart.CanCollide = false
                enemy.Humanoid.WalkSpeed = 0
                enemy.Head.CanCollide = false
                enemy.HumanoidRootPart.Size = Vector3.new(1,1,1)
                topos(enemy.HumanoidRootPart.CFrame)
                Attack()
            until not enemy.Parent or enemy.Humanoid.Health <= 0 or not _G.AutoFarmBlazeEmber or not _G.OnBlzeQuest
        end
    end

    local function autoDestroyHydraTrees()
        local positions = {
            CFrame.new(5260.28223, 1004.24329, 347.062622),
            CFrame.new(5237.94775, 1004.24329, 429.596344),
            CFrame.new(5320.87793, 1004.24329, 439.152954),
            CFrame.new(5346.70752, 1004.24329, 359.389008)
        }
        local HRP = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
        if not HRP then return end
        for _, pos in ipairs(positions) do
            if (HRP.Position - pos.Position).Magnitude <= 3 then
                useAllSkill()
            else
                topos(pos)
            end
        end
    end

    task.spawn(function()
        while task.wait(0.2) do
            if _G.AutoFarmBlazeEmber and _G.OnBlzeQuest then
                if _G.BlazeEmberQuest == "Venomous Assailant" then
                    autoKill("Venomous Assailant", CFrame.new(4789.29639, 1078.59082, 962.764099))
                elseif _G.BlazeEmberQuest == "Hydra Enforcer" then
                    autoKill("Hydra Enforcer", CFrame.new(4789.29639, 1078.59082, 962.764099))
                elseif _G.BlazeEmberQuest == "Destroy 10 trees" then
                    autoDestroyHydraTrees()
                end
            end
        end
    end)

    --------------------------
    -- WindUI Toggles & Buttons
    --------------------------
    DragonDojoTab:Toggle({
        Title = "Auto Farm Blaze Ember",
        Callback = function(value)
            _G.AutoFarmBlazeEmber = value
        end
    })

    DragonDojoTab:Toggle({
        Title = "Auto Collect Blaze Ember",
        Callback = function(value)
            _G.AutoCollectBlazeEmber = value
        end
    })

    task.spawn(function()
        while task.wait(0.5) do
            if _G.AutoCollectBlazeEmber then
                pcall(CollectBlazeEmber)
            end
        end
    end)

    DragonDojoTab:Button({
        Title = "Teleport To Dragon Hunter",
        Callback = function()
            topos(CFrame.new(5864.86377, 1209.55066, 812.775024))
        end
    })

    DragonDojoTab:Button({
        Title = "Craft Volcanic Magnet",
        Callback = function()
            ReplicatedStorage.Remotes.CommF_:InvokeServer("CraftItem", "Craft", "Volcanic Magnet")
        end
    })
end




local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")
local Players = game:GetService("Players")
local LocalPlayer = Players.LocalPlayer
local Settings = {}
Settings["Player Tween Speed"] = 350 -- ✅ Correct
local speed = Settings["Player Tween Speed"]


-- Tween teleport function

local TweenService = game:GetService("TweenService")
local Players = game:GetService("Players")
local LocalPlayer = Players.LocalPlayer

-- Clean tween teleport function
function topos(targetCFrame)
	local character = LocalPlayer.Character
	if not character or not character:FindFirstChild("HumanoidRootPart") then return end

	local hrp = character.HumanoidRootPart

	-- Create a Root part if it doesn't exist
	local root = character:FindFirstChild("Root")
	if not root then
		root = Instance.new("Part")
		root.Size = Vector3.new(1,0.5,1)
		root.Anchored = true
		root.CanCollide = false
		root.Transparency = 1
		root.Name = "Root"
		root.Parent = character
		root.CFrame = hrp.CFrame
	end

	-- Tween Root to target
	local distance = (root.Position - targetCFrame.Position).Magnitude
	local speed = _G.Settings.Setting["Player Tween Speed"] or 50
	local tweenInfo = TweenInfo.new(distance / speed, Enum.EasingStyle.Linear)
	local tween = TweenService:Create(root, tweenInfo, {CFrame = targetCFrame})
	tween:Play()
	tween.Completed:Wait()

	-- Snap HRP to Root after tween
	hrp.CFrame = root.CFrame
end

-- ===============================
-- WORLD TELEPORT BUTTONS
-- ===============================

Tabs.TeleportTab:Button({Title = "Teleport To First Sea", Callback = function()
    ReplicatedStorage.Remotes.CommF_:InvokeServer("TravelMain")
end})
Tabs.TeleportTab:Button({Title = "Teleport To Second Sea", Callback = function()
    ReplicatedStorage.Remotes.CommF_:InvokeServer("TravelDressrosa")
end})
Tabs.TeleportTab:Button({Title = "Teleport To Third Sea", Callback = function()
    ReplicatedStorage.Remotes.CommF_:InvokeServer("TravelZou")
end})

-- ===============================
-- ISLAND DROPDOWN
-- ===============================

local islandOptions = {}

if World1 then
    islandOptions = {
        "WindMill","Marine","Middle Town","Jungle","Pirate Village","Desert","Snow Island",
        "MarineFord","Colosseum","Sky Island 1","Sky Island 2","Sky Island 3","Prison",
        "Magma Village","Under Water Island","Fountain City","Shank Room","Mob Island"
    }
elseif World2 then
    islandOptions = {
        "The Cafe","Frist Spot","Dark Area","Flamingo Mansion","Flamingo Room","Green Zone",
        "Factory","Colossuim","Zombie Island","Two Snow Mountain","Punk Hazard","Cursed Ship",
        "Ice Castle","Forgotten Island","Ussop Island","Mini Sky Island"
    }
elseif World3 then
    islandOptions = {
        "Mansion","Port Town","Great Tree","Castle On The Sea","MiniSky","Hydra Island",
        "Floating Turtle","Haunted Castle","Ice Cream Island","Peanut Island","Cake Island",
        "Cocoa Island","Candy Island","Tiki Outpost","Dragon Dojo"
    }
end

Tabs.TeleportTab:Dropdown({
    Title = "Choose Island",
    Values = islandOptions,
    Multi = false,
    AllowNone = false,
    Callback = function(value)
        _G.SelectIsland = value
    end
})


Tabs.TeleportTab:Toggle({
	Title = "Teleport",
	Description = "Tween To Island",
	Callback = function(value)
		_G.TeleportIsland = value
		spawn(function()
			while _G.TeleportIsland do
				task.wait() -- small delay
				if _G.SelectIsland then
					local cf

		if _G.SelectIsland == "WindMill" then
				topos(CFrame.new(979.79895019531, 16.516613006592, 1429.0466308594));
			elseif _G.SelectIsland == "Marine" then
				topos(CFrame.new(-2566.4296875, 6.8556680679321, 2045.2561035156));
			elseif _G.SelectIsland == "Middle Town" then
				topos(CFrame.new(-690.33081054688, 15.09425163269, 1582.2380371094));
			elseif _G.SelectIsland == "Jungle" then
				topos(CFrame.new(-1612.7957763672, 36.852081298828, 149.12843322754));
			elseif _G.SelectIsland == "Pirate Village" then
				topos(CFrame.new(-1181.3093261719, 4.7514905929565, 3803.5456542969));
			elseif _G.SelectIsland == "Desert" then
				topos(CFrame.new(944.15789794922, 20.919729232788, 4373.3002929688));
			elseif _G.SelectIsland == "Snow Island" then
				topos(CFrame.new(1347.8067626953, 104.66806030273, -1319.7370605469));
			elseif _G.SelectIsland == "MarineFord" then
				topos(CFrame.new(-4914.8212890625, 50.963626861572, 4281.0278320313));
			elseif _G.SelectIsland == "Colosseum" then
				topos(CFrame.new(-1427.6203613281, 7.2881078720093, -2792.7722167969));
			elseif _G.SelectIsland == "Sky Island 1" then
				topos(CFrame.new(-4869.1025390625, 733.46051025391, -2667.0180664063));
			elseif _G.SelectIsland == "Sky Island 2" then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-4607.82275, 872.54248, -1667.55688));
			elseif _G.SelectIsland == "Sky Island 3" then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-7894.6176757813, 5547.1416015625, -380.29119873047));
			elseif _G.SelectIsland == "Prison" then
				topos(CFrame.new(4875.330078125, 5.6519818305969, 734.85021972656));
			elseif _G.SelectIsland == "Magma Village" then
				topos(CFrame.new(-5247.7163085938, 12.883934020996, 8504.96875));
			elseif _G.SelectIsland == "Under Water Island" then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(61163.8515625, 11.6796875, 1819.7841796875));
			elseif _G.SelectIsland == "Fountain City" then
				topos(CFrame.new(5127.1284179688, 59.501365661621, 4105.4458007813));
			elseif _G.SelectIsland == "Shank Room" then
				topos(CFrame.new(-1442.16553, 29.8788261, -28.3547478));
			elseif _G.SelectIsland == "Mob Island" then
				topos(CFrame.new(-2850.20068, 7.39224768, 5354.99268));
			elseif _G.SelectIsland == "The Cafe" then
				topos(CFrame.new(-380.47927856445, 77.220390319824, 255.82550048828));
			elseif _G.SelectIsland == "Frist Spot" then
				topos(CFrame.new(-11.311455726624, 29.276733398438, 2771.5224609375));
			elseif _G.SelectIsland == "Dark Area" then
				topos(CFrame.new(3780.0302734375, 22.652164459229, -3498.5859375));
			elseif _G.SelectIsland == "Flamingo Mansion" then
				topos(CFrame.new(-483.73370361328, 332.0383605957, 595.32708740234));
			elseif _G.SelectIsland == "Flamingo Room" then
				topos(CFrame.new(2284.4140625, 15.152037620544, 875.72534179688));
			elseif _G.SelectIsland == "Green Zone" then
				topos(CFrame.new(-2448.5300292969, 73.016105651855, -3210.6306152344));
			elseif _G.SelectIsland == "Factory" then
				topos(CFrame.new(424.12698364258, 211.16171264648, -427.54049682617));
			elseif _G.SelectIsland == "Colossuim" then
				topos(CFrame.new(-1503.6224365234, 219.7956237793, 1369.3101806641));
			elseif _G.SelectIsland == "Zombie Island" then
				topos(CFrame.new(-5622.033203125, 492.19604492188, -781.78552246094));
			elseif _G.SelectIsland == "Two Snow Mountain" then
				topos(CFrame.new(753.14288330078, 408.23559570313, -5274.6147460938));
			elseif _G.SelectIsland == "Punk Hazard" then
				topos(CFrame.new(-6127.654296875, 15.951762199402, -5040.2861328125));
			elseif _G.SelectIsland == "Cursed Ship" then
				topos(CFrame.new(923.40197753906, 125.05712890625, 32885.875));
			elseif _G.SelectIsland == "Ice Castle" then
				topos(CFrame.new(6148.4116210938, 294.38687133789, -6741.1166992188));
			elseif _G.SelectIsland == "Forgotten Island" then
				topos(CFrame.new(-3032.7641601563, 317.89672851563, -10075.373046875));
			elseif _G.SelectIsland == "Ussop Island" then
				topos(CFrame.new(4816.8618164063, 8.4599885940552, 2863.8195800781));
			elseif _G.SelectIsland == "Mini Sky Island" then
				topos(CFrame.new(-288.74060058594, 49326.31640625, -35248.59375));
			elseif _G.SelectIsland == "Great Tree" then
				topos(CFrame.new(2681.2736816406, 1682.8092041016, -7190.9853515625));
			elseif _G.SelectIsland == "Castle On The Sea" then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-5083.26025390625, 314.6056823730469, -3175.673095703125));
			elseif _G.SelectIsland == "MiniSky" then
				topos(CFrame.new(-260.65557861328, 49325.8046875, -35253.5703125));
			elseif _G.SelectIsland == "Port Town" then
				topos(CFrame.new(-290.7376708984375, 6.729952812194824, 5343.5537109375));
			elseif _G.SelectIsland == "Hydra Island" then
				topos(CFrame.new(5291.24951, 1005.4433, 393.762421, 0.994222522, 0.00000000945717726, -0.10733854, -0.00000000708227299, 1, 0.0000000225065655, 0.10733854, -0.0000000216163336, 0.994222522));
			elseif _G.SelectIsland == "Floating Turtle" then
				topos(CFrame.new(-13274.528320313, 531.82073974609, -7579.22265625));
			elseif _G.SelectIsland == "Mansion" then
				(game:GetService("ReplicatedStorage")).Remotes.CommF_:InvokeServer("requestEntrance", Vector3.new(-12471.169921875, 374.94024658203, -7551.677734375));
			elseif _G.SelectIsland == "Haunted Castle" then
				topos(CFrame.new(-9515.3720703125, 164.00624084473, 5786.0610351562));
			elseif _G.SelectIsland == "Ice Cream Island" then
				topos(CFrame.new(-902.56817626953, 79.93204498291, -10988.84765625));
			elseif _G.SelectIsland == "Peanut Island" then
				topos(CFrame.new(-2062.7475585938, 50.473892211914, -10232.568359375));
			elseif _G.SelectIsland == "Cake Island" then
				topos(CFrame.new(-1884.7747802734375, 19.327526092529297, -11666.8974609375));
			elseif _G.SelectIsland == "Cocoa Island" then
				topos(CFrame.new(87.94276428222656, 73.55451202392578, -12319.46484375));
			elseif _G.SelectIsland == "Candy Island" then
				topos(CFrame.new(-1014.4241943359375, 149.11068725585938, -14555.962890625));
			elseif _G.SelectIsland == "Tiki Outpost" then
				topos(CFrame.new(-16218.6826, 9.08636189, 445.618408, -0.0610186495, 0.00000000110512588, -0.99813664, -0.0000000183458475, 1, 0.00000000222871765, 0.99813664, 0.0000000184476558, -0.0610186495));
			elseif _G.SelectIsland == "Dragon Dojo" then
				topos(CFrame.new(5743.31934, 1206.90991, 936.011047, 0.475779682, -0.00000000366404773, -0.879564524, 0.0000000254969592, 1, 0.00000000962622693, 0.879564524, -0.000000027006184, 0.475779682));
			end;
					if cf then
						topos(cf)
					end
				end
			end
		end)
	end
})


-- ===============================
-- NPC DROPDOWN
-- ===============================

local npcOptions = {}

if World1 then
    npcOptions = {"Random Devil Fruit","Blox Fruits Dealer","Remove Devil Fruit",
                  "Ability Teacher","Dark Step","Electro","Fishman Karate"}
elseif World2 then
    npcOptions = {"Dargon Berath","Mtsterious Man","Mysterious Scientist","Awakening Expert",
                  "Nerd","Bar Manager","Blox Fruits Dealer","Trevor","Enhancement Editor",
                  "Pirate Recruiter","Marines Recruiter","Chemist","Cyborg","Ghoul Mark",
                  "Guashiem","El Admin","El Rodolfo","Arowe"}
elseif World3 then
    npcOptions = {"Blox Fruits Dealer","Remove Devil Fruit","Horned Man","Hungey Man",
                  "Previous Hero","Butler","Lunoven","Trevor","Elite Hunter","Player Hunter",
                  "Uzoth"}
end

Tabs.TeleportTab:Dropdown({
    Title = "Choose NPC",
    Values = npcOptions,
    Multi = false,
    AllowNone = false,
    Callback = function(value)
        _G.SelectNPC = value
    end
})
Tabs.TeleportTab:Toggle({
    Title = "Teleport",
    Description = "Tween To NPC",
    Callback = function(value)
        _G.TeleportNPC = value
        spawn(function()
            while _G.TeleportNPC do
                task.wait()

                if _G.SelectNPC then
                    local npcCFrame = _G.NPCPositions and _G.NPCPositions[_G.SelectNPC]

                  			if _G.SelectNPC == "Dragon Breath" then
				topos(CFrame.new(703.372986, 186.985519, 654.522034, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Mysterious Man" then
				topos(CFrame.new(-2574.43335, 1627.92371, -3739.35767, 0.378697902, -0.00000000906400288, 0.92552036, -0.00000000895582009, 1, 0.0000000134578926, -0.92552036, -0.0000000133852689, 0.378697902));
			elseif _G.SelectNPC == "Mysterious Scientist" then
				topos(CFrame.new(-6437.87793, 250.645355, -4498.92773, 0.502376854, -0.0000000101223634, -0.864648759, 0.0000000234106086, 1, 0.00000000189508653, 0.864648759, -0.0000000211940012, 0.502376854));
			elseif _G.SelectNPC == "Awakening Expert" then
				topos(CFrame.new(-408.098846, 16.0459061, 247.432846, 0.028394036, 0.000000000617599138, 0.999596894, -0.00000000557905944, 1, -0.000000000459372484, -0.999596894, -0.00000000556376767, 0.028394036));
			elseif _G.SelectNPC == "Nerd" then
				topos(CFrame.new(-401.783722, 73.0859299, 262.306702, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Bar Manager" then
				topos(CFrame.new(-385.84726, 73.0458984, 316.088806, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Blox Fruits Dealer" then
				topos(CFrame.new(-450.725464, 73.0458984, 355.636902, -0.780352175, -0.000000027266168, 0.625340283, 0.00000000978516468, 1, 0.0000000558128797, -0.625340283, 0.0000000496727601, -0.780352175));
			elseif _G.SelectNPC == "Trevor" then
				topos(CFrame.new(-341.498322, 331.886444, 643.024963, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Plokster" then
				topos(CFrame.new(-1885.16016, 88.3838196, -1912.28723, -0.513468027, 0, 0.858108759, 0, 1, 0, -0.858108759, 0, -0.513468027));
			elseif _G.SelectNPC == "Enhancement Editor" then
				topos(CFrame.new(-346.820221, 72.9856339, 1194.36218, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Pirate Recruiter" then
				topos(CFrame.new(-428.072998, 72.9495239, 1445.32422, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Marines Recruiter" then
				topos(CFrame.new(-1349.77295, 72.9853363, -1045.12964, 0.866493046, 0, -0.499189168, 0, 1, 0, 0.499189168, 0, 0.866493046));
			elseif _G.SelectNPC == "Chemist" then
				topos(CFrame.new(-2777.45288, 72.9919434, -3572.25732, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Ghoul Mark" then
				topos(CFrame.new(635.172546, 125.976357, 33219.832, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Cyborg" then
				topos(CFrame.new(629.146851, 312.307373, -531.624146, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Guashiem" then
				topos(CFrame.new(937.953003, 181.083359, 33277.9297, 1, -0.0000000860126406, 0.0000000000000000381773896, 0.0000000860126406, 1, -0.000000000000000189969598, -0.000000000000000038177373, 0.000000000000000189969598, 1));
			elseif _G.SelectNPC == "El Admin" then
				topos(CFrame.new(1322.80835, 126.345039, 33135.8789, 0.988783717, -0.0000000869797603, -0.149354503, 0.0000000862223786, 1, -0.0000000115461916, 0.149354503, -0.00000000146101409, 0.988783717));
			elseif _G.SelectNPC == "El Rodolfo" then
				topos(CFrame.new(941.228699, 40.4686775, 32778.9922, -0.818029106, -0.0000000119524382, 0.575176775, -0.0000000128741648, 1, 0.00000000247053866, -0.575176775, -0.00000000538394795, -0.818029106));
			elseif _G.SelectNPC == "Arowe" then
				topos(CFrame.new(-1994.51038, 125.519142, -72.2622986, -0.16715166, -0.0000000655417338, -0.985931218, -0.0000000713315558, 1, -0.0000000543836585, 0.985931218, 0.0000000612376851, -0.16715166));
			elseif _G.SelectNPC == "Random Devil Fruit" then
				topos(CFrame.new(-1436.19727, 61.8777695, 4.75247526, -0.557794094, 0.0000000274216543, 0.829979479, 0.0000000583273234, 1, 0.00000000616037932, -0.829979479, 0.0000000518467118, -0.557794094));
			elseif _G.SelectNPC == "Blox Fruits Dealer" then
				topos(CFrame.new(-923.255066, 7.67800522, 1608.61011, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Remove Devil Fruit" then
				topos(CFrame.new(-5574.96582, 1087.42297, -2659.6189, 0.374604106, -0, -0.92718488, 0, 1, -0, 0.92718488, 0, 0.374604106));
			elseif _G.SelectNPC == "Ability Teacher" then
				topos(CFrame.new(-1057.67822, 9.65220833, 1799.49146, -0.865874112, -0.0000000926330159, 0.500262439, -0.0000000733759435, 1, 0.00000005816689, -0.500262439, 0.0000000136579752, -0.865874112));
			elseif _G.SelectNPC == "Dark Step" then
				topos(CFrame.new(-987.873047, 13.7778397, 3989.4978, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Electro" then
				topos(CFrame.new(-5389.49561, 13.283, -2149.80151, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Fishman Karate" then
				topos(CFrame.new(61581.8047, 18.8965912, 987.832703, 1, 0, 0, 0, 1, 0, 0, 0, 1));
			elseif _G.SelectNPC == "Random Devil Fruit" then
				topos(CFrame.new(-12491, 337, -7449));
			elseif _G.SelectNPC == "Blox Fruits Dealer" then
				topos(CFrame.new(-12511, 337, -7448));
			elseif _G.SelectNPC == "Remove Devil Fruit" then
				topos(CFrame.new(-5571, 1089, -2661));
			elseif _G.SelectNPC == "Horned Man" then
				topos(CFrame.new(-11890, 931, -8760));
			elseif _G.SelectNPC == "Hungey Man" then
				topos(CFrame.new(-10919, 624, -10268));
			elseif _G.SelectNPC == "Previous Hero" then
				topos(CFrame.new(-10368, 332, -10128));
			elseif _G.SelectNPC == "Butler" then
				topos(CFrame.new(-5125, 316, -3130));
			elseif _G.SelectNPC == "Lunoven" then
				topos(CFrame.new(-5117, 316, -3093));
			elseif _G.SelectNPC == "Elite Hunter" then
				topos(CFrame.new(-5420, 314, -2828));
			elseif _G.SelectNPC == "Player Hunter" then
				topos(CFrame.new(-5559, 314, -2840));
			elseif _G.SelectNPC == "Uzoth" then
				topos(CFrame.new(-9785, 852, 6667));
                    end

                    -- Stop the toggle after teleporting
                    _G.TeleportNPC = false
                end
            end
        end)
    end
})



--// Fruit Notification
Tabs.BringTab:Toggle({
    Title = "Fruit Notification",
    Callback = function(value)
        _G.Settings.Fruit["Fruit Notification"] = value
        getgenv().SaveSetting()
        task.spawn(function()
            while _G.Settings.Fruit["Fruit Notification"] do
                task.wait(2)
                for _, v in pairs(workspace:GetChildren()) do
                    if string.find(v.Name, "Fruit") then
                        WindUI:Notify({ Title = "Fruit Spawned!", Content = "🍎 "..v.Name, Duration = 3 })
                    end
                end
            end
        end)
    end
})
--// Teleport To Fruit (Instant)
Tabs.BringTab:Toggle({
    Title = "Teleport To Fruit (Instant)",
    Callback = function(value)
        _G.TeleportFruitInstant = value
        task.spawn(function()
            while _G.TeleportFruitInstant do
                task.wait(0.2)
                pcall(function()
                    local hrp = game.Players.LocalPlayer.Character and game.Players.LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
                    if not hrp then return end
                    for _, v in pairs(workspace:GetChildren()) do
                        if v:IsA("Tool") and v:FindFirstChild("Handle") and string.find(v.Name, "Fruit") then
                            hrp.CFrame = v.Handle.CFrame + Vector3.new(0, 3, 0) -- offset so you don’t get stuck
                            WindUI:Notify({
                                Title = "Fruit Teleported",
                                Content = "Teleported to " .. v.Name,
                                Duration = 3
                            })
                            break -- teleport to first fruit only
                        end
                    end
                end)
            end
        end)
    end
})

--// Tween To Fruit
Tabs.BringTab:Toggle({
    Title = "Tween To Fruit",
    Callback = function(value)
        _G.TweenFruit = value
        task.spawn(function()
            while _G.TweenFruit do
                task.wait(0.2)
                pcall(function()
                    local hrp = game.Players.LocalPlayer.Character and game.Players.LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
                    if not hrp then return end
                    for _, v in pairs(workspace:GetChildren()) do
                        if v:IsA("Tool") and v:FindFirstChild("Handle") and string.find(v.Name, "Fruit") then
                            topos(v.Handle.CFrame + Vector3.new(0, 3, 0)) -- safe tween above fruit
                            WindUI:Notify({
                                Title = "Fruit Tween",
                                Content = "Tweening to " .. v.Name,
                                Duration = 3
                            })
                            break -- tween to first fruit only
                        end
                    end
                end)
            end
        end)
    end
})


--// Grab All Fruits
Tabs.BringTab:Button({
    Title = "Grab All Fruits",
    Callback = function()
        for _, v in pairs(workspace:GetChildren()) do
            if v:IsA("Tool") and v:FindFirstChild("Handle") then
                v.Handle.CFrame = game.Players.LocalPlayer.Character.HumanoidRootPart.CFrame
            end
        end
    end
})

--// Rain Fruit
Tabs.BringTab:Button({
    Title = "Rain Fruit",
    Callback = function()
        for _, obj in pairs(game:GetObjects("rbxassetid://14759368201")[1]:GetChildren()) do
            obj.Parent = workspace.Map
            obj:MoveTo(LocalPlayer.Character.PrimaryPart.Position + Vector3.new(math.random(-50,50),100,math.random(-50,50)))
            if obj.Fruit:FindFirstChild("AnimationController") then
                obj.Fruit.AnimationController:LoadAnimation(obj.Fruit.Idle):Play()
            end
            obj.Handle.Touched:Connect(function(c)
                if c.Parent == LocalPlayer.Character then
                    obj.Parent = LocalPlayer.Backpack
                    LocalPlayer.Character.Humanoid:EquipTool(obj)
                end
            end)
        end
    end
})





Tabs.PlayerTab:Section({Title = "Sliders", Icon = "adjustments"})
Tabs.PlayerTab:Slider({
    Title = "WalkSpeed",
    Value = {Min = 1, Max = 1000, Default = 16},
    Step = 1,
    Callback = function(Value)
        local player = game:GetService("Players").LocalPlayer
        local character = player.Character or player.CharacterAdded:Wait()
        local humanoid = character:FindFirstChildWhichIsA("Humanoid")

        if humanoid then
            humanoid.WalkSpeed = Value

            -- Keep WalkSpeed locked at chosen value even if game changes it
            if HumanModCons and HumanModCons.wsLoop then
                HumanModCons.wsLoop:Disconnect()
            end

            HumanModCons = HumanModCons or {}
            HumanModCons.wsLoop = humanoid:GetPropertyChangedSignal("WalkSpeed"):Connect(function()
                if humanoid.WalkSpeed ~= Value then
                    humanoid.WalkSpeed = Value
                end
            end)

            -- Also handle character respawns
            if HumanModCons.wsCA then
                HumanModCons.wsCA:Disconnect()
            end
            HumanModCons.wsCA = player.CharacterAdded:Connect(function(newChar)
                humanoid = newChar:WaitForChild("Humanoid")
                humanoid.WalkSpeed = Value
                HumanModCons.wsLoop = humanoid:GetPropertyChangedSignal("WalkSpeed"):Connect(function()
                    if humanoid.WalkSpeed ~= Value then
                        humanoid.WalkSpeed = Value
                    end
                end)
            end)
        end
    end
})

local Players = game:GetService("Players")
local LocalPlayer = Players.LocalPlayer

-- container for connections
local HumanModCons = HumanModCons or {}

local function setJumpHeight(humanoid, value)
    -- force JumpHeight mode
    humanoid.UseJumpPower = false
    humanoid.JumpHeight = value
end

Tabs.PlayerTab:Slider({
    Title = "Jump Height",
    Value = {Min = 1, Max = 1000, Default = 16}, -- ✅ correct format
    Step = 1,
    Callback = function(value)
        local char = LocalPlayer.Character or LocalPlayer.CharacterAdded:Wait()
        local humanoid = char:FindFirstChildWhichIsA("Humanoid")

        if humanoid then
            setJumpHeight(humanoid, value)

            -- keep jump height locked
            if HumanModCons.jhLoop then
                HumanModCons.jhLoop:Disconnect()
            end
            HumanModCons.jhLoop = humanoid:GetPropertyChangedSignal("JumpHeight"):Connect(function()
                if humanoid.JumpHeight ~= value then
                    humanoid.JumpHeight = value
                end
            end)

            -- handle respawns
            if HumanModCons.jhCA then
                HumanModCons.jhCA:Disconnect()
            end
            HumanModCons.jhCA = LocalPlayer.CharacterAdded:Connect(function(newChar)
                humanoid = newChar:WaitForChild("Humanoid")
                setJumpHeight(humanoid, value)
                HumanModCons.jhLoop = humanoid:GetPropertyChangedSignal("JumpHeight"):Connect(function()
                    if humanoid.JumpHeight ~= value then
                        humanoid.JumpHeight = value
                    end
                end)
            end)
        end
    end
})







local RunService = game:GetService("RunService")
local Players = game:GetService("Players")
local LocalPlayer = Players.LocalPlayer
local Noclipping = nil

Tabs.PlayerTab:Toggle({
    Title = "Noclip",
    Default = false,
    Callback = function(state)
        if state then
            -- ✅ Enable Noclip
            Noclipping = RunService.Stepped:Connect(function()
                local char = LocalPlayer.Character
                if char then
                    for _, part in ipairs(char:GetDescendants()) do
                        if part:IsA("BasePart") then
                            part.CanCollide = false
                        end
                    end
                end
            end)
        else
            -- ❌ Disable Noclip
            if Noclipping then
                Noclipping:Disconnect()
                Noclipping = nil
            end

            -- restore collisions
            local char = LocalPlayer.Character
            if char then
                for _, part in ipairs(char:GetDescendants()) do
                    if part:IsA("BasePart") then
                        part.CanCollide = true
                    end
                end
            end
        end
    end,
})



Tabs.PlayerTab:Toggle({
    Title = "Anti Afk",
    Value = false,
    Callback = function(state)
        -- Variables to store created objects and connections
        local ScreenGui, idledConnection, pulseCoroutine

        if state then
            wait(0.5)

            local TweenService = game:GetService("TweenService")
            local Players = game:GetService("Players")
            local VirtualUser = game:GetService("VirtualUser")

            local player = Players.LocalPlayer

            -- Create ScreenGui
            ScreenGui = Instance.new("ScreenGui")
            ScreenGui.Name = "AntiAFKGui"
            ScreenGui.Parent = game.CoreGui
            ScreenGui.ZIndexBehavior = Enum.ZIndexBehavior.Sibling

            -- Main Frame
            local MainFrame = Instance.new("Frame")
            MainFrame.Size = UDim2.new(0, 360, 0, 120)
            MainFrame.Position = UDim2.new(0.7, 0, 0.1, 0)
            MainFrame.AnchorPoint = Vector2.new(0.5, 0.5)
            MainFrame.BackgroundColor3 = Color3.fromRGB(32, 32, 40)
            MainFrame.BorderSizePixel = 0
            MainFrame.Parent = ScreenGui
            MainFrame.Active = true
            MainFrame.Draggable = true
            MainFrame.Name = "MainFrame"

            local UICornerMain = Instance.new("UICorner")
            UICornerMain.CornerRadius = UDim.new(0, 16)
            UICornerMain.Parent = MainFrame

            local Gradient = Instance.new("UIGradient")
            Gradient.Color = ColorSequence.new{
                ColorSequenceKeypoint.new(0, Color3.fromRGB(48, 48, 60)),
                ColorSequenceKeypoint.new(1, Color3.fromRGB(28, 28, 36))
            }
            Gradient.Rotation = 90
            Gradient.Parent = MainFrame

            local UIStroke = Instance.new("UIStroke")
            UIStroke.Color = Color3.fromRGB(0, 0, 0)
            UIStroke.Transparency = 0.75
            UIStroke.Thickness = 4
            UIStroke.Parent = MainFrame

            -- Title Label
            local TitleLabel = Instance.new("TextLabel")
            TitleLabel.Size = UDim2.new(1, -32, 0, 36)
            TitleLabel.Position = UDim2.new(0, 16, 0, 12)
            TitleLabel.BackgroundTransparency = 1
            TitleLabel.Font = Enum.Font.FredokaOne
            TitleLabel.Text = "Anti AFK"
            TitleLabel.TextColor3 = Color3.fromRGB(0, 255, 255)
            TitleLabel.TextSize = 28
            TitleLabel.TextXAlignment = Enum.TextXAlignment.Left
            TitleLabel.Parent = MainFrame

            -- Status Label
            local StatusLabel = Instance.new("TextLabel")
            StatusLabel.Size = UDim2.new(1, -32, 0, 40)
            StatusLabel.Position = UDim2.new(0, 16, 0, 64)
            StatusLabel.BackgroundTransparency = 1
            StatusLabel.Font = Enum.Font.FredokaOne
            StatusLabel.Text = "Status: Active"
            StatusLabel.TextColor3 = Color3.fromRGB(0, 255, 255)
            StatusLabel.TextSize = 22
            StatusLabel.TextXAlignment = Enum.TextXAlignment.Left
            StatusLabel.TextWrapped = true
            StatusLabel.Parent = MainFrame

            -- Animate StatusLabel color pulse
            pulseCoroutine = coroutine.create(function()
                while ScreenGui.Parent do
                    for i = 0, 1, 0.02 do
                        if not ScreenGui.Parent then break end
                        StatusLabel.TextColor3 = Color3.fromHSV(0.5 + 0.1 * math.sin(i * math.pi * 2), 1, 1)
                        wait(0.03)
                    end
                end
            end)
            coroutine.resume(pulseCoroutine)

            -- Anti AFK logic connection
            idledConnection = player.Idled:Connect(function()
                VirtualUser:CaptureController()
                VirtualUser:ClickButton2(Vector2.new())
                StatusLabel.Text = "Roblox tried to kick you but failed!"
                wait(2)
                StatusLabel.Text = "Status: Active"
            end)

        else
            -- Toggle OFF: cleanup

            -- Disconnect idled connection safely
            if idledConnection and idledConnection.Connected then
                idledConnection:Disconnect()
                idledConnection = nil
            end

            -- Stop pulse coroutine by removing GUI (which breaks its loop)
            if pulseCoroutine and coroutine.status(pulseCoroutine) ~= "dead" then
                -- just let it end naturally by removing GUI
                pulseCoroutine = nil
            end

            -- Remove GUI
            local existingGui = game.CoreGui:FindFirstChild("AntiAFKGui")
            if existingGui then
                existingGui:Destroy()
            end
        end
    end,
})



-- LocalScript inside StarterPlayerScripts
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local LocalPlayer = Players.LocalPlayer
local highlights = {}
local ESPEnabled = false

-- Settings
local FILL_TRANSPARENCY = 0.5
local OUTLINE_TRANSPARENCY = 0

-- Team color function
local function getTeamColor(plr)
    if plr.Team and plr.Team.Name == "Pirates" then
        return Color3.fromRGB(255, 0, 0) -- Red
    elseif plr.Team and plr.Team.Name == "Marines" then
        return Color3.fromRGB(0, 255, 255) -- Cyan
    elseif plr.Team and plr.Team.Name == "Lobby" then
        return Color3.fromRGB(255, 255, 255) -- White
    else
        return Color3.fromRGB(255, 70, 70) -- Default reddish
    end
end

-- Round numbers
local function numberRound(n)
    return math.floor(tonumber(n) + 0.5)
end

-- Add nametag
local function addNametag(player, color)
    if not player.Character then return end
    local head = player.Character:FindFirstChild("Head")
    if not head then return end

    local gui = head:FindFirstChild("Nametag")
    if not gui then
        gui = Instance.new("BillboardGui")
        gui.Name = "Nametag"
        gui.Adornee = head
        gui.Size = UDim2.new(0, 200, 0, 40)
        gui.AlwaysOnTop = true
        gui.StudsOffset = Vector3.new(0, 2.5, 0)
        gui.Parent = head

        local label = Instance.new("TextLabel")
        label.Name = "Info"
        label.Size = UDim2.new(1, 0, 1, 0)
        label.BackgroundTransparency = 1
        label.Font = Enum.Font.GothamBold
        label.TextStrokeTransparency = 0.1
        label.TextScaled = true
        label.Parent = gui
    end

    gui.Info.TextColor3 = color

    -- Build nametag text
    local text = player.Name
    if player.Team and player.Team.Name == "Killer" then
        text = player.Name .. " | Killer"
    else
        -- show distance
        if LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("Head") then
            local lpPos = LocalPlayer.Character.Head.Position
            local headPos = head.Position
            local dist = (lpPos - headPos).Magnitude
            text = string.format("%s | %dm", player.Name, numberRound(dist))
        end
    end

    gui.Info.Text = text
end

-- Add ESP (Highlight + Nametag)
local function addESP(player)
    if player == LocalPlayer then return end
    if not ESPEnabled then return end

    if highlights[player] then
        highlights[player]:Destroy()
        highlights[player] = nil
    end

    if player.Character then
        local color = getTeamColor(player)

        -- Highlight
        local highlight = Instance.new("Highlight")
        highlight.Adornee = player.Character
        highlight.FillColor = color
        highlight.FillTransparency = FILL_TRANSPARENCY
        highlight.OutlineTransparency = OUTLINE_TRANSPARENCY
        highlight.OutlineColor = color
        highlight.Parent = workspace

        highlights[player] = highlight

        -- Nametag
        addNametag(player, color)
    end
end

-- Remove ESP safely
local function removeESP(player)
    if highlights[player] then
        highlights[player]:Destroy()
        highlights[player] = nil
    end
    if player.Character and player.Character:FindFirstChild("Head") then
        local head = player.Character.Head
        local tag = head:FindFirstChild("Nametag")
        if tag then tag:Destroy() end
    end
end

-- Clear all ESP
local function clearESP()
    for _, plr in ipairs(Players:GetPlayers()) do
        if plr ~= LocalPlayer then
            removeESP(plr)
        end
    end
end

-- Setup players
local function setupPlayer(player)
    if player ~= LocalPlayer then
        if player.Character then
            addESP(player)
        end
        player.CharacterAdded:Connect(function()
            task.wait(0.1)
            addESP(player)
        end)
        player.AncestryChanged:Connect(function(_, parent)
            if not parent then
                removeESP(player)
            end
        end)
    end
end

for _, plr in ipairs(Players:GetPlayers()) do
    setupPlayer(plr)
end

Players.PlayerAdded:Connect(setupPlayer)
Players.PlayerRemoving:Connect(removeESP)

-- 🔁 Auto update loop (every second)
task.spawn(function()
    while true do
        task.wait()
        if ESPEnabled then
            for _, plr in ipairs(Players:GetPlayers()) do
                if plr ~= LocalPlayer and plr.Character then
                    local color = getTeamColor(plr)
                    addNametag(plr, color)
                    if highlights[plr] then
                        highlights[plr].FillColor = color
                        highlights[plr].OutlineColor = color
                    end
                end
            end
        end
    end
end)

-- 🔘 WindUI Toggle
Tabs.PlayerTab:Toggle({
    Title = "Player ESP",
    Default = false,
    Callback = function(val)
        ESPEnabled = val
        if not val then
            clearESP()
        else
            for _, plr in ipairs(Players:GetPlayers()) do
                if plr ~= LocalPlayer then
                    addESP(plr)
                end
            end
        end

        WindUI:Notify({
            Title = "Player ESP",
            Content = val and "Enabled" or "Disabled",
            Duration = 3
        })
    end
})


-- Auto Active Race V4 toggle
local raceV4Enabled = true

Tabs.PlayerTab:Toggle({
    Title = "Auto Active Race V4",
    Callback = function(value)
        raceV4Enabled = value

        -- Only run the loop if toggled ON
        if raceV4Enabled then
            spawn(function()
                while raceV4Enabled do
                    wait(0.2)
                    local char = game:GetService("Players").LocalPlayer.Character
                    if char and char:FindFirstChild("RaceEnergy") and char:FindFirstChild("RaceTransformed") then
                        if tonumber(char.RaceEnergy.Value) == 1 and char.RaceTransformed.Value == false then
                            game:GetService("VirtualInputManager"):SendKeyEvent(true, "Y", false, game)
                            wait(0.1)
                            game:GetService("VirtualInputManager"):SendKeyEvent(false, "Y", false, game)
                        end
                    end
                end
            end)
        end
    end
})



Tabs.PlayerTab:Button(
    {
        Title = "FlyGUi",
        Callback = function()
            -- Instances:

            local main = Instance.new("ScreenGui")
            local Frame = Instance.new("Frame")
            local up = Instance.new("TextButton")
            local down = Instance.new("TextButton")
            local onof = Instance.new("TextButton")
            local TextLabel = Instance.new("TextLabel")
            local plus = Instance.new("TextButton")
            local speed = Instance.new("TextLabel")
            local mine = Instance.new("TextButton")

            --Properties:

            main.Name = "main"
            main.Parent = game.Players.LocalPlayer:WaitForChild("PlayerGui")
            main.ZIndexBehavior = Enum.ZIndexBehavior.Sibling

            Frame.Parent = main
            Frame.BackgroundColor3 = Color3.fromRGB(163, 255, 137)
            Frame.BorderColor3 = Color3.fromRGB(103, 221, 213)
            Frame.Position = UDim2.new(0.100320168, 0, 0.379746825, 0)
            Frame.Size = UDim2.new(0, 190, 0, 57)

            up.Name = "up"
            up.Parent = Frame
            up.BackgroundColor3 = Color3.fromRGB(79, 255, 152)
            up.Size = UDim2.new(0, 44, 0, 28)
            up.Font = Enum.Font.SourceSans
            up.Text = "UP"
            up.TextColor3 = Color3.fromRGB(0, 0, 0)
            up.TextSize = 14.000

            down.Name = "down"
            down.Parent = Frame
            down.BackgroundColor3 = Color3.fromRGB(215, 255, 121)
            down.Position = UDim2.new(0, 0, 0.491228074, 0)
            down.Size = UDim2.new(0, 44, 0, 28)
            down.Font = Enum.Font.SourceSans
            down.Text = "DOWN"
            down.TextColor3 = Color3.fromRGB(0, 0, 0)
            down.TextSize = 14.000

            onof.Name = "onof"
            onof.Parent = Frame
            onof.BackgroundColor3 = Color3.fromRGB(255, 249, 74)
            onof.Position = UDim2.new(0.702823281, 0, 0.491228074, 0)
            onof.Size = UDim2.new(0, 56, 0, 28)
            onof.Font = Enum.Font.SourceSans
            onof.Text = "fly"
            onof.TextColor3 = Color3.fromRGB(0, 0, 0)
            onof.TextSize = 14.000

            TextLabel.Parent = Frame
            TextLabel.BackgroundColor3 = Color3.fromRGB(242, 60, 255)
            TextLabel.Position = UDim2.new(0.469327301, 0, 0, 0)
            TextLabel.Size = UDim2.new(0, 100, 0, 28)
            TextLabel.Font = Enum.Font.SourceSans
            TextLabel.Text = "gui by SudaisXCheats"
            TextLabel.TextColor3 = Color3.fromRGB(0, 0, 0)
            TextLabel.TextScaled = true
            TextLabel.TextSize = 14.000
            TextLabel.TextWrapped = true

            plus.Name = "plus"
            plus.Parent = Frame
            plus.BackgroundColor3 = Color3.fromRGB(133, 145, 255)
            plus.Position = UDim2.new(0.231578946, 0, 0, 0)
            plus.Size = UDim2.new(0, 45, 0, 28)
            plus.Font = Enum.Font.SourceSans
            plus.Text = "+"
            plus.TextColor3 = Color3.fromRGB(0, 0, 0)
            plus.TextScaled = true
            plus.TextSize = 14.000
            plus.TextWrapped = true

            speed.Name = "speed"
            speed.Parent = Frame
            speed.BackgroundColor3 = Color3.fromRGB(255, 85, 0)
            speed.Position = UDim2.new(0.468421042, 0, 0.491228074, 0)
            speed.Size = UDim2.new(0, 44, 0, 28)
            speed.Font = Enum.Font.SourceSans
            speed.Text = "1"
            speed.TextColor3 = Color3.fromRGB(0, 0, 0)
            speed.TextScaled = true
            speed.TextSize = 14.000
            speed.TextWrapped = true

            mine.Name = "mine"
            mine.Parent = Frame
            mine.BackgroundColor3 = Color3.fromRGB(123, 255, 247)
            mine.Position = UDim2.new(0.231578946, 0, 0.491228074, 0)
            mine.Size = UDim2.new(0, 45, 0, 29)
            mine.Font = Enum.Font.SourceSans
            mine.Text = "-"
            mine.TextColor3 = Color3.fromRGB(0, 0, 0)
            mine.TextScaled = true
            mine.TextSize = 14.000
            mine.TextWrapped = true

            speeds = 1

            local speaker = game:GetService("Players").LocalPlayer

            local chr = game.Players.LocalPlayer.Character
            local hum = chr and chr:FindFirstChildWhichIsA("Humanoid")

            nowe = false

            game:GetService("StarterGui"):SetCore(
                "SendNotification",
                {
                    Title = "GO SUB TO HIM",
                    Text = "fly gui by SudaisXCheats",
                    Icon = "rbxthumb://type=Asset&id=5107182114&w=150&h=150"
                }
            )
            Duration = 16

            Frame.Active = true -- main = gui
            Frame.Draggable = true

            onof.MouseButton1Down:connect(
                function()
                    if nowe == true then
                        nowe = false

                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Climbing, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.FallingDown, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Flying, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Freefall, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.GettingUp, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Jumping, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Landed, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Physics, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.PlatformStanding, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Ragdoll, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Running, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.RunningNoPhysics, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Seated, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.StrafingNoPhysics, true)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Swimming, true)
                        speaker.Character.Humanoid:ChangeState(Enum.HumanoidStateType.RunningNoPhysics)
                    else
                        nowe = true

                        for i = 1, speeds do
                            spawn(
                                function()
                                    local hb = game:GetService("RunService").Heartbeat

                                    tpwalking = true
                                    local chr = game.Players.LocalPlayer.Character
                                    local hum = chr and chr:FindFirstChildWhichIsA("Humanoid")
                                    while tpwalking and hb:Wait() and chr and hum and hum.Parent do
                                        if hum.MoveDirection.Magnitude > 0 then
                                            chr:TranslateBy(hum.MoveDirection)
                                        end
                                    end
                                end
                            )
                        end
                        game.Players.LocalPlayer.Character.Animate.Disabled = true
                        local Char = game.Players.LocalPlayer.Character
                        local Hum =
                            Char:FindFirstChildOfClass("Humanoid") or Char:FindFirstChildOfClass("AnimationController")

                        for i, v in next, Hum:GetPlayingAnimationTracks() do
                            v:AdjustSpeed(0)
                        end
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Climbing, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.FallingDown, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Flying, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Freefall, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.GettingUp, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Jumping, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Landed, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Physics, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.PlatformStanding, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Ragdoll, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Running, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.RunningNoPhysics, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Seated, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.StrafingNoPhysics, false)
                        speaker.Character.Humanoid:SetStateEnabled(Enum.HumanoidStateType.Swimming, false)
                        speaker.Character.Humanoid:ChangeState(Enum.HumanoidStateType.Swimming)
                    end

                    if
                        game:GetService("Players").LocalPlayer.Character:FindFirstChildOfClass("Humanoid").RigType ==
                            Enum.HumanoidRigType.R6
                     then
                        local LocalPlayer = game.Players.LocalPlayer
                        local torso = LocalPlayer.Character.Torso
                        local flying = true
                        local deb = true
                        local ctrl = {f = 0, b = 0, l = 0, r = 0}
                        local lastctrl = {f = 0, b = 0, l = 0, r = 0}
                        local maxspeed = 50
                        local speed = 0

                        local bg = Instance.new("BodyGyro", torso)
                        bg.P = 9e4
                        bg.maxTorque = Vector3.new(9e9, 9e9, 9e9)
                        bg.cframe = torso.CFrame
                        local bv = Instance.new("BodyVelocity", torso)
                        bv.velocity = Vector3.new(0, 0.1, 0)
                        bv.maxForce = Vector3.new(9e9, 9e9, 9e9)
                        if nowe == true then
                            LocalPlayer.Character.Humanoid.PlatformStand = true
                        end
                        while nowe == true or game:GetService("Players").LocalPlayer.Character.Humanoid.Health == 0 do
                            game:GetService("RunService").RenderStepped:Wait()

                            if ctrl.l + ctrl.r ~= 0 or ctrl.f + ctrl.b ~= 0 then
                                speed = speed + .5 + (speed / maxspeed)
                                if speed > maxspeed then
                                    speed = maxspeed
                                end
                            elseif not (ctrl.l + ctrl.r ~= 0 or ctrl.f + ctrl.b ~= 0) and speed ~= 0 then
                                speed = speed - 1
                                if speed < 0 then
                                    speed = 0
                                end
                            end
                            if (ctrl.l + ctrl.r) ~= 0 or (ctrl.f + ctrl.b) ~= 0 then
                                bv.velocity =
                                    ((game.Workspace.CurrentCamera.CoordinateFrame.lookVector * (ctrl.f + ctrl.b)) +
                                    ((game.Workspace.CurrentCamera.CoordinateFrame *
                                        CFrame.new(ctrl.l + ctrl.r, (ctrl.f + ctrl.b) * .2, 0).p) -
                                        game.Workspace.CurrentCamera.CoordinateFrame.p)) *
                                    speed
                                lastctrl = {f = ctrl.f, b = ctrl.b, l = ctrl.l, r = ctrl.r}
                            elseif (ctrl.l + ctrl.r) == 0 and (ctrl.f + ctrl.b) == 0 and speed ~= 0 then
                                bv.velocity =
                                    ((game.Workspace.CurrentCamera.CoordinateFrame.lookVector *
                                    (lastctrl.f + lastctrl.b)) +
                                    ((game.Workspace.CurrentCamera.CoordinateFrame *
                                        CFrame.new(lastctrl.l + lastctrl.r, (lastctrl.f + lastctrl.b) * .2, 0).p) -
                                        game.Workspace.CurrentCamera.CoordinateFrame.p)) *
                                    speed
                            else
                                bv.velocity = Vector3.new(0, 0, 0)
                            end
                            --  game.Players.LocalPlayer.Character.Animate.Disabled = true
                            bg.cframe =
                                game.Workspace.CurrentCamera.CoordinateFrame *
                                CFrame.Angles(-math.rad((ctrl.f + ctrl.b) * 50 * speed / maxspeed), 0, 0)
                        end
                        ctrl = {f = 0, b = 0, l = 0, r = 0}
                        lastctrl = {f = 0, b = 0, l = 0, r = 0}
                        speed = 0
                        bg:Destroy()
                        bv:Destroy()
                        LocalPlayer.Character.Humanoid.PlatformStand = false
                        game.Players.LocalPlayer.Character.Animate.Disabled = false
                        tpwalking = false
                    else
                        local LocalPlayer = game.Players.LocalPlayer
                        local UpperTorso = LocalPlayer.Character.UpperTorso
                        local flying = true
                        local deb = true
                        local ctrl = {f = 0, b = 0, l = 0, r = 0}
                        local lastctrl = {f = 0, b = 0, l = 0, r = 0}
                        local maxspeed = 50
                        local speed = 0

                        local bg = Instance.new("BodyGyro", UpperTorso)
                        bg.P = 9e4
                        bg.maxTorque = Vector3.new(9e9, 9e9, 9e9)
                        bg.cframe = UpperTorso.CFrame
                        local bv = Instance.new("BodyVelocity", UpperTorso)
                        bv.velocity = Vector3.new(0, 0.1, 0)
                        bv.maxForce = Vector3.new(9e9, 9e9, 9e9)
                        if nowe == true then
                            LocalPlayer.Character.Humanoid.PlatformStand = true
                        end
                        while nowe == true or game:GetService("Players").LocalPlayer.Character.Humanoid.Health == 0 do
                            wait()

                            if ctrl.l + ctrl.r ~= 0 or ctrl.f + ctrl.b ~= 0 then
                                speed = speed + .5 + (speed / maxspeed)
                                if speed > maxspeed then
                                    speed = maxspeed
                                end
                            elseif not (ctrl.l + ctrl.r ~= 0 or ctrl.f + ctrl.b ~= 0) and speed ~= 0 then
                                speed = speed - 1
                                if speed < 0 then
                                    speed = 0
                                end
                            end
                            if (ctrl.l + ctrl.r) ~= 0 or (ctrl.f + ctrl.b) ~= 0 then
                                bv.velocity =
                                    ((game.Workspace.CurrentCamera.CoordinateFrame.lookVector * (ctrl.f + ctrl.b)) +
                                    ((game.Workspace.CurrentCamera.CoordinateFrame *
                                        CFrame.new(ctrl.l + ctrl.r, (ctrl.f + ctrl.b) * .2, 0).p) -
                                        game.Workspace.CurrentCamera.CoordinateFrame.p)) *
                                    speed
                                lastctrl = {f = ctrl.f, b = ctrl.b, l = ctrl.l, r = ctrl.r}
                            elseif (ctrl.l + ctrl.r) == 0 and (ctrl.f + ctrl.b) == 0 and speed ~= 0 then
                                bv.velocity =
                                    ((game.Workspace.CurrentCamera.CoordinateFrame.lookVector *
                                    (lastctrl.f + lastctrl.b)) +
                                    ((game.Workspace.CurrentCamera.CoordinateFrame *
                                        CFrame.new(lastctrl.l + lastctrl.r, (lastctrl.f + lastctrl.b) * .2, 0).p) -
                                        game.Workspace.CurrentCamera.CoordinateFrame.p)) *
                                    speed
                            else
                                bv.velocity = Vector3.new(0, 0, 0)
                            end

                            bg.cframe =
                                game.Workspace.CurrentCamera.CoordinateFrame *
                                CFrame.Angles(-math.rad((ctrl.f + ctrl.b) * 50 * speed / maxspeed), 0, 0)
                        end
                        ctrl = {f = 0, b = 0, l = 0, r = 0}
                        lastctrl = {f = 0, b = 0, l = 0, r = 0}
                        speed = 0
                        bg:Destroy()
                        bv:Destroy()
                        LocalPlayer.Character.Humanoid.PlatformStand = false
                        game.Players.LocalPlayer.Character.Animate.Disabled = false
                        tpwalking = false
                    end
                end
            )

            up.MouseButton1Down:connect(
                function()
                    game.Players.LocalPlayer.Character.HumanoidRootPart.CFrame =
                        game.Players.LocalPlayer.Character.HumanoidRootPart.CFrame * CFrame.new(0, 2, 0)
                end
            )

            down.MouseButton1Down:connect(
                function()
                    game.Players.LocalPlayer.Character.HumanoidRootPart.CFrame =
                        game.Players.LocalPlayer.Character.HumanoidRootPart.CFrame * CFrame.new(0, -2, 0)
                end
            )

            game:GetService("Players").LocalPlayer.CharacterAdded:Connect(
                function(char)
                    wait(0.7)
                    game.Players.LocalPlayer.Character.Humanoid.PlatformStand = false
                    game.Players.LocalPlayer.Character.Animate.Disabled = false
                end
            )

            plus.MouseButton1Down:connect(
                function()
                    speeds = speeds + 1
                    speed.Text = speeds
                    if nowe == true then
                        tpwalking = false
                        for i = 1, speeds do
                            spawn(
                                function()
                                    local hb = game:GetService("RunService").Heartbeat

                                    tpwalking = true
                                    local chr = game.Players.LocalPlayer.Character
                                    local hum = chr and chr:FindFirstChildWhichIsA("Humanoid")
                                    while tpwalking and hb:Wait() and chr and hum and hum.Parent do
                                        if hum.MoveDirection.Magnitude > 0 then
                                            chr:TranslateBy(hum.MoveDirection)
                                        end
                                    end
                                end
                            )
                        end
                    end
                end
            )
            mine.MouseButton1Down:connect(
                function()
                    if speeds == 1 then
                        speed.Text = "can not be less than 1"
                        wait(1)
                        speed.Text = speeds
                    else
                        speeds = speeds - 1
                        speed.Text = speeds
                        if nowe == true then
                            tpwalking = false
                            for i = 1, speeds do
                                spawn(
                                    function()
                                        local hb = game:GetService("RunService").Heartbeat

                                        tpwalking = true
                                        local chr = game.Players.LocalPlayer.Character
                                        local hum = chr and chr:FindFirstChildWhichIsA("Humanoid")
                                        while tpwalking and hb:Wait() and chr and hum and hum.Parent do
                                            if hum.MoveDirection.Magnitude > 0 then
                                                chr:TranslateBy(hum.MoveDirection)
                                            end
                                        end
                                    end
                                )
                            end
                        end
                    end
                end
            )
            -- The function that takes place when the button is pressed
        end
    }
)


local Players = game:GetService("Players")
local LocalPlayer = Players.LocalPlayer
local TweenService = game:GetService("TweenService")
local RunService = game:GetService("RunService")
local MAX_SPEED = 350

-- Tween function to move player smoothly
local function tweenTo(part)
    local hrp = LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("HumanoidRootPart")
    if not hrp or not part then return end
    local distance = (hrp.Position - part.Position).Magnitude
    local travelTime = math.max(distance / MAX_SPEED, 0.05)
    local tween = TweenService:Create(hrp, TweenInfo.new(travelTime, Enum.EasingStyle.Linear), {CFrame = part.CFrame + Vector3.new(0, 3, 0)})
    tween:Play()
    tween.Completed:Wait()
end

-- Get all player names except local player
local function getPlayersList()
    local list = {}
    for _, plr in ipairs(Players:GetPlayers()) do
        if plr ~= LocalPlayer then
            table.insert(list, plr.Name)
        end
    end
    return list
end

-- Dropdown for selecting player
local SelectedPlayer
local PlayerDropdown = Tabs.TrollTab:Dropdown({
    Title = "Choose Player",
    Values = getPlayersList(),
    Multi = false,
    AllowNone = false,
    Callback = function(value)
        SelectedPlayer = value
        _G.SelectedPlayer = value
    end
})

-- Refresh player list
Tabs.TrollTab:Button({
    Title = "Refresh Player List",
    Callback = function()
        PlayerDropdown:Clear()
        for _, name in ipairs(getPlayersList()) do
            PlayerDropdown:Add(name)
        end
    end
})

-- Spectate player toggle
local Spectate = false
Tabs.TrollTab:Toggle({
    Title = "Spectate Player",
    Callback = function(value)
        Spectate = value
        spawn(function()
            while Spectate do
                if SelectedPlayer and Players:FindFirstChild(SelectedPlayer) and Players[SelectedPlayer].Character then
                    local targetHumanoid = Players[SelectedPlayer].Character:FindFirstChild("Humanoid")
                    if targetHumanoid then
                        workspace.CurrentCamera.CameraSubject = targetHumanoid
                    end
                end
                task.wait(0.1)
            end
            workspace.CurrentCamera.CameraSubject = LocalPlayer.Character:FindFirstChild("Humanoid")
        end)
    end
})

-- Teleport to player toggle
local TeleportToPlayer = false
Tabs.TrollTab:Toggle({
    Title = "Teleport To Player",
    Callback = function(value)
        TeleportToPlayer = value
        spawn(function()
            while TeleportToPlayer do
                if SelectedPlayer and Players:FindFirstChild(SelectedPlayer) and Players[SelectedPlayer].Character then
                    local hrp = Players[SelectedPlayer].Character:FindFirstChild("HumanoidRootPart")
                    if hrp then
                        tweenTo(hrp)
                    end
                end
                task.wait()
            end
        end)
    end
})

-- Auto kill selected player toggle
local AutoKillPlayer = false
Tabs.TrollTab:Toggle({
    Title = "Auto Kill Player",
    Callback = function(value)
        AutoKillPlayer = value
    end
})

-- Auto kill loop
spawn(function()
    while task.wait(0.2) do
        if AutoKillPlayer and SelectedPlayer and Players:FindFirstChild(SelectedPlayer) then
            local targetChar = Players[SelectedPlayer].Character
            if targetChar and targetChar:FindFirstChild("Humanoid") and targetChar.Humanoid.Health > 0 then
                repeat
                    RunService.Heartbeat:Wait()
                    EquipWeapon(_G.Settings.Main["Selected Weapon"])
                    Attack()
                    AutoHaki()
                    targetChar.HumanoidRootPart.CanCollide = false
                    tweenTo(targetChar.HumanoidRootPart)
                    
                    spawn(function()
                        pcall(function()
                            if _G.Settings.Main["Selected Weapon"] == SelectWeaponGun then
                                local args = {targetChar.HumanoidRootPart.Position, targetChar.HumanoidRootPart}
                                LocalPlayer.Character[SelectWeaponGun].RemoteFunctionShoot:InvokeServer(unpack(args))
                            else
                                game:GetService("VirtualUser"):CaptureController()
                                game:GetService("VirtualUser"):Button1Down(Vector2.new(1280, 672))
                            end
                        end)
                    end)
                until not AutoKillPlayer or not Players:FindFirstChild(SelectedPlayer) or targetChar.Humanoid.Health <= 0
            end
        end
    end
end)



-- WindUI-ready Aimbot / Combat integration for Tabs.TrollTab
local Players = game:GetService("Players")
local LocalPlayer = Players.LocalPlayer
local RunService = game:GetService("RunService")

-- Ensure settings tables exist
_G.Settings = _G.Settings or {}
_G.Settings.Combat = _G.Settings.Combat or {}

-- Helper: safe SaveSetting call if available
local function SafeSave()
    if type(getgenv) == "function" and type(getgenv().SaveSetting) == "function" then
        pcall(getgenv().SaveSetting)
    end
end

-- Nearest-player trackers (keeps names only)
local PlayerSelectAimbot = nil
local TargetPlayerAim = nil

-- Background loop: find nearest player for Aimbot Gun
spawn(function()
    while task.wait(0.2) do
        pcall(function()
            if not LocalPlayer or not LocalPlayer.Character or not LocalPlayer.Character:FindFirstChild("HumanoidRootPart") then
                PlayerSelectAimbot = nil
                return
            end

            local hrp = LocalPlayer.Character.HumanoidRootPart
            local closestDist = math.huge
            local chosen = nil
            for _, plr in ipairs(Players:GetPlayers()) do
                if plr ~= LocalPlayer and plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") then
                    local otherHRP = plr.Character.HumanoidRootPart
                    local dist = (otherHRP.Position - hrp.Position).Magnitude
                    if dist < closestDist then
                        closestDist = dist
                        chosen = plr.Name
                    end
                end
            end
            PlayerSelectAimbot = chosen
        end)
    end
end)

-- Background loop: find nearest player for Skill Aimbot
spawn(function()
    while task.wait(0.2) do
        pcall(function()
            if not LocalPlayer or not LocalPlayer.Character or not LocalPlayer.Character:FindFirstChild("HumanoidRootPart") then
                TargetPlayerAim = nil
                return
            end

            local hrp = LocalPlayer.Character.HumanoidRootPart
            local closestDist = math.huge
            local chosen = nil
            for _, plr in ipairs(Players:GetPlayers()) do
                if plr ~= LocalPlayer and plr.Character and plr.Character:FindFirstChild("HumanoidRootPart") then
                    local otherHRP = plr.Character.HumanoidRootPart
                    local dist = (otherHRP.Position - hrp.Position).Magnitude
                    if dist < closestDist then
                        closestDist = dist
                        chosen = plr.Name
                    end
                end
            end
            TargetPlayerAim = chosen
        end)
    end
end)

-- Aimbot Gun runtime (fires weapon remote)
spawn(function()
    while task.wait(0.12) do
        pcall(function()
            if not (_G.Settings and _G.Settings.Combat and _G.Settings.Combat["Aimbot Gun"]) then return end
            local targetName = PlayerSelectAimbot
            if not targetName then return end
            local targetPlr = Players:FindFirstChild(targetName)
            if not targetPlr or not targetPlr.Character then return end
            local targetHRP = targetPlr.Character:FindFirstChild("HumanoidRootPart")
            if not targetHRP then return end

            -- find player's equipped gun/tool
            if LocalPlayer and LocalPlayer.Character then
                local tool = LocalPlayer.Character:FindFirstChild(SelectWeaponGun)
                if tool and tool:FindFirstChild("Cooldown") and tool:FindFirstChild("RemoteFunctionShoot") then
                    pcall(function()
                        tool.Cooldown.Value = 0
                        tool.RemoteFunctionShoot:InvokeServer(targetHRP.Position, targetHRP)
                        -- simulate click (same as original)
                        local vu = game:GetService("VirtualUser")
                        vu:CaptureController()
                        vu:Button1Down(Vector2.new(1280, 672))
                    end)
                end
            end
        end)
    end
end)

-- Skill Aimbot Nearest: RenderStepped firing for precise timing
RunService.RenderStepped:Connect(function()
    pcall(function()
        if not (_G.Settings and _G.Settings.Combat and _G.Settings.Combat["Aimbot Skill Nearest"]) then return end
        local targetName = TargetPlayerAim
        if not targetName then return end
        local targetPlr = Players:FindFirstChild(targetName)
        if not targetPlr or not targetPlr.Character then return end
        local targetHRP = targetPlr.Character:FindFirstChild("HumanoidRootPart")
        if not targetHRP then return end

        if LocalPlayer and LocalPlayer.Character then
            local tool = LocalPlayer.Character:FindFirstChildOfClass("Tool")
            if tool and tool:FindFirstChild("MousePos") and tool:FindFirstChild("RemoteEvent") then
                pcall(function()
                    -- remote expects position
                    tool.RemoteEvent:FireServer(targetHRP.Position)
                end)
            end
        end
    end)
end)

-- Aimbot Skill (all) loop
spawn(function()
    while task.wait(0.2) do
        pcall(function()
            if not (_G.Settings and _G.Settings.Combat and _G.Settings.Combat["Aimbot Skill"]) then return end
            if not PlayerSelectAimbot then return end
            local plr = Players:FindFirstChild(PlayerSelectAimbot)
            if not plr or not plr.Character then return end
            local hrp = plr.Character:FindFirstChild("HumanoidRootPart")
            if not hrp then return end
            if LocalPlayer and LocalPlayer.Character then
                local tool = LocalPlayer.Character:FindFirstChildOfClass("Tool")
                if tool and tool:FindFirstChild("MousePos") and tool:FindFirstChild("RemoteEvent") then
                    pcall(function()
                        tool.RemoteEvent:FireServer(hrp.Position)
                    end)
                end
            end
        end)
    end
end)

-- Keep PvP enabled loop (non-UI)
spawn(function()
    while task.wait(0.5) do
        pcall(function()
            if _G.Settings and _G.Settings.Combat and _G.Settings.Combat["Enable PvP"] then
                local gui = LocalPlayer and LocalPlayer:FindFirstChild("PlayerGui") and LocalPlayer.PlayerGui:FindFirstChild("Main")
                if gui and gui.TopHUDList and gui.PvpDisabled and gui.PvpDisabled.Visible then
                    pcall(function()
                        game:GetService("ReplicatedStorage").Remotes.CommF_:InvokeServer("EnablePvp")
                    end)
                end
            end
        end)
    end
end)

-- -----------------------
-- WindUI toggles (Tabs.TrollTab)
-- -----------------------
-- Aimbot Gun toggle
Tabs.TrollTab:Toggle({
    Title = "Aimbot Gun",
    Callback = function(value)
        _G.Settings.Combat["Aimbot Gun"] = value
        SafeSave()
    end
})

-- Aimbot Skill Nearest toggle
Tabs.TrollTab:Toggle({
    Title = "Aimbot Skill Nearest",
    Callback = function(value)
        _G.Settings.Combat["Aimbot Skill Nearest"] = value
        SafeSave()
    end
})

-- Aimbot Skill (all) toggle
Tabs.TrollTab:Toggle({
    Title = "Aimbot Skill",
    Callback = function(value)
        _G.Settings.Combat["Aimbot Skill"] = value
        SafeSave()
    end
})

-- Enable PvP toggle
Tabs.TrollTab:Toggle({
    Title = "Enable PvP",
    Callback = function(value)
        _G.Settings.Combat["Enable PvP"] = value
        SafeSave()
    end
})



-- Safe Mode toggle
local SafeMode = false
Tabs.TrollTab:Toggle({
    Title = "Safe Mode",
    Callback = function(value)
        SafeMode = value
        StopTween(SafeMode)
    end
})

-- Safe Mode auto-teleport loop
spawn(function()
    while task.wait() do
        if SafeMode and LocalPlayer.Character and LocalPlayer.Character:FindFirstChild("Humanoid") then
            local PlayerHRP = LocalPlayer.Character.HumanoidRootPart.CFrame
            if LocalPlayer.Character.Humanoid.Health <= 2000 then
                repeat
                    task.wait()
                    topos(PlayerHRP * CFrame.new(0, 10000, 0))
                until LocalPlayer.Character.Humanoid.Health >= 5000 or not SafeMode
            end
        end
    end
end)

-- Respawn button
Tabs.TrollTab:Button({
    Title = "Respawn",
    Callback = function()
        game:GetService("ReplicatedStorage").Remotes.CommF_:InvokeServer("SetTeam", "Pirates")
    end
})






local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local LocalPlayer = Players.LocalPlayer

-- STAT POINTS PARAGRAPH
local PointStatParagraph = Tabs.StatsTab:Paragraph({
    Title = "Stat Points",
    Icon = "circle-dot",
    Desc = "Checking..."
})

task.spawn(function()
    while task.wait() do
        pcall(function()
            PointStatParagraph:SetDesc("Stat Points: " .. tostring(LocalPlayer.Data.Points.Value))
        end)
    end
end)

-- TOGGLE VARIABLES
local AutoMelee, AutoDefense, AutoSword, AutoGun, AutoFruit = false, false, false, false, false

-- STAT TOGGLES
Tabs.StatsTab:Toggle({
    Title = "Melee",
    Value = false,
    Callback = function(value)
        AutoMelee = value
    end
})

Tabs.StatsTab:Toggle({
    Title = "Defense",
    Value = false,
    Callback = function(value)
        AutoDefense = value
    end
})

Tabs.StatsTab:Toggle({
    Title = "Sword",
    Value = false,
    Callback = function(value)
        AutoSword = value
    end
})

Tabs.StatsTab:Toggle({
    Title = "Gun",
    Value = false,
    Callback = function(value)
        AutoGun = value
    end
})

Tabs.StatsTab:Toggle({
    Title = "Devil Fruit",
    Value = false,
    Callback = function(value)
        AutoFruit = value
    end
})

-- POINTS PER ALLOCATION SLIDER
local PointStats = 1
Tabs.StatsTab:Slider({
    Title = "Points to add",
    Value = { Min = 1, Max = 100, Default = 1 },
    Step = 1,
    Callback = function(value)
        PointStats = value
    end
})


-- AUTO STAT ALLOCATION LOOP
task.spawn(function()
    while task.wait() do
        if LocalPlayer.Data.Points.Value >= PointStats then
            if AutoMelee then
                pcall(function()
                    ReplicatedStorage.Remotes.CommF_:InvokeServer("AddPoint", "Melee", PointStats)
                end)
            end
            if AutoDefense then
                pcall(function()
                    ReplicatedStorage.Remotes.CommF_:InvokeServer("AddPoint", "Defense", PointStats)
                end)
            end
            if AutoSword then
                pcall(function()
                    ReplicatedStorage.Remotes.CommF_:InvokeServer("AddPoint", "Sword", PointStats)
                end)
            end
            if AutoGun then
                pcall(function()
                    ReplicatedStorage.Remotes.CommF_:InvokeServer("AddPoint", "Gun", PointStats)
                end)
            end
            if AutoFruit then
                pcall(function()
                    ReplicatedStorage.Remotes.CommF_:InvokeServer("AddPoint", "Demon Fruit", PointStats)
                end)
            end
        end
    end
end)

-- STAT PARAGRAPHS
local MeleeParagraph = Tabs.StatsTab:Paragraph({ Title = "Melee", Icon = "circle-dot", Desc = "Checking..." })
local DefenseParagraph = Tabs.StatsTab:Paragraph({ Title = "Defense", Icon = "circle-dot", Desc = "Checking..." })
local SwordParagraph = Tabs.StatsTab:Paragraph({ Title = "Sword", Icon = "circle-dot", Desc = "Checking..." })
local GunParagraph = Tabs.StatsTab:Paragraph({ Title = "Gun", Icon = "circle-dot", Desc = "Checking..." })
local FruitParagraph = Tabs.StatsTab:Paragraph({ Title = "Fruit", Icon = "circle-dot", Desc = "Checking..." })

-- UPDATE STAT PARAGRAPHS
task.spawn(function()
    while task.wait() do
        pcall(function()
            MeleeParagraph:SetDesc("Melee: " .. LocalPlayer.Data.Stats.Melee.Level.Value)
            DefenseParagraph:SetDesc("Defense: " .. LocalPlayer.Data.Stats.Defense.Level.Value)
            SwordParagraph:SetDesc("Sword: " .. LocalPlayer.Data.Stats.Sword.Level.Value)
            GunParagraph:SetDesc("Gun: " .. LocalPlayer.Data.Stats.Gun.Level.Value)
            FruitParagraph:SetDesc("Fruit: " .. LocalPlayer.Data.Stats["Demon Fruit"].Level.Value)
        end)
    end
end)




-- Divider
divider1 = Window:Divider()

-- Tabs
WindowTab = Window:Tab({
    Title = "Window and File Configuration",
    Icon = "settings",
    Desc = "Manage window settings and file configurations.",
    ShowTabTitle = true
})

CreateThemeTab = Window:Tab({
    Title = "Create Theme",
    Icon = "palette",
    Desc = "Design and apply custom themes."
})

local HttpService = game:GetService("HttpService")
local folderPath = "WindUI"
makefolder(folderPath)

-- Save / Load functions
local function SaveFile(fileName, data)
    local filePath = folderPath .. "/" .. fileName .. ".json"
    writefile(filePath, HttpService:JSONEncode(data))
end

local function LoadFile(fileName)
    local filePath = folderPath .. "/" .. fileName .. ".json"
    if isfile(filePath) then
        return HttpService:JSONDecode(readfile(filePath))
    end
end

local function ListFiles()
    local files = {}
    for _, file in ipairs(listfiles(folderPath)) do
        local name = file:match("([^/]+)%.json$")
        if name then table.insert(files, name) end
    end
    return files
end

-- WindowTab Section
WindowTab:Section({ Title = "Window", Icon = "app-window-mac" })

local themeValues = {}
for name, _ in pairs(WindUI:GetThemes()) do
    table.insert(themeValues, name)
end

local themeDropdown = WindowTab:Dropdown({
    Title = "Select Theme",
    Multi = false,
    AllowNone = false,
    Value = nil,
    Values = themeValues,
    Callback = function(theme) WindUI:SetTheme(theme) end
})
themeDropdown:Select(WindUI:GetCurrentTheme())

local ToggleTransparency = WindowTab:Toggle({
    Title = "Toggle Window Transparency",
    Value = WindUI:GetTransparency(),
    Callback = function(e) Window:ToggleTransparency(e) end
})

-- Save / Load Section
WindowTab:Section({ Title = "Save" })

local fileNameInput = ""
WindowTab:Input({
    Title = "Write File Name",
    Placeholder = "Enter file name",
    Callback = function(text) fileNameInput = text end
})

WindowTab:Button({
    Title = "Save File",
    Callback = function()
        if fileNameInput ~= "" then
            SaveFile(fileNameInput, {
                Transparent = WindUI:GetTransparency(),
                Theme = WindUI:GetCurrentTheme()
            })
        end
    end
})

WindowTab:Section({ Title = "Load" })

local filesDropdown = WindowTab:Dropdown({
    Title = "Select File",
    Multi = false,
    AllowNone = true,
    Values = ListFiles(),
    Callback = function(selectedFile) fileNameInput = selectedFile end
})

WindowTab:Button({
    Title = "Load File",
    Callback = function()
        if fileNameInput ~= "" then
            local data = LoadFile(fileNameInput)
            if data then
                if data.Transparent then
                    Window:ToggleTransparency(data.Transparent)
                    ToggleTransparency:SetValue(data.Transparent)
                end
                if data.Theme then WindUI:SetTheme(data.Theme) end
                WindUI:Notify({
                    Title = "File Loaded",
                    Content = "Loaded data: " .. HttpService:JSONEncode(data),
                    Duration = 5,
                })
            end
        end
    end
})

WindowTab:Button({
    Title = "Overwrite File",
    Callback = function()
        if fileNameInput ~= "" then
            SaveFile(fileNameInput, {
                Transparent = WindUI:GetTransparency(),
                Theme = WindUI:GetCurrentTheme()
            })
        end
    end
})

WindowTab:Button({
    Title = "Refresh List",
    Callback = function()
        filesDropdown:Refresh(ListFiles())
    end
})

-- Theme Creation
local currentThemeName = WindUI:GetCurrentTheme()
local themes = WindUI:GetThemes()
local ThemeAccent = themes[currentThemeName].Accent
local ThemeOutline = themes[currentThemeName].Outline
local ThemeText = themes[currentThemeName].Text
local ThemePlaceholderText = themes[currentThemeName].Placeholder

local function updateTheme()
    WindUI:AddTheme({
        Name = currentThemeName,
        Accent = ThemeAccent,
        Outline = ThemeOutline,
        Text = ThemeText,
        Placeholder = ThemePlaceholderText
    })
    WindUI:SetTheme(currentThemeName)
end

local CreateInput = CreateThemeTab:Input({
    Title = "Theme Name",
    Value = currentThemeName,
    Callback = function(name) currentThemeName = name end
})

CreateThemeTab:Colorpicker({
    Title = "Background Color",
    Default = Color3.fromHex(ThemeAccent),
    Callback = function(color) ThemeAccent = color:ToHex() end
})

CreateThemeTab:Colorpicker({
    Title = "Outline Color",
    Default = Color3.fromHex(ThemeOutline),
    Callback = function(color) ThemeOutline = color:ToHex() end
})

CreateThemeTab:Colorpicker({
    Title = "Text Color",
    Default = Color3.fromHex(ThemeText),
    Callback = function(color) ThemeText = color:ToHex() end
})

CreateThemeTab:Colorpicker({
    Title = "Placeholder Text Color",
    Default = Color3.fromHex(ThemePlaceholderText),
    Callback = function(color) ThemePlaceholderText = color:ToHex() end
})

CreateThemeTab:Button({
    Title = "Update Theme",
    Callback = function() updateTheme() end
})

print("✅ Loader works for everyone!")
"""

@app.route("/decode")
def serve_script():
    # Encode the script to Base64
    encoded_script = base64.b64encode(REAL_SCRIPT.encode()).decode()
    return Response(encoded_script, mimetype="text/plain")

@app.route("/script")
def home():
    return "Sudais is better than you 😎"

if __name__ == "__main__":
    # Run on all interfaces, port 5000
    app.run(host="0.0.0.0", port=5000)
