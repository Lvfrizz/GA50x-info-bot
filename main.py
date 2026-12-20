import discord
from discord.ext import commands, tasks
from discord import app_commands
from rcon.source import Client
import asyncio
import os
import json
from datetime import datetime, timezone

TOKEN = os.getenv("DISCORD_TOKEN")
SERVERS_JSON = os.getenv("SERVERS", "{}")
SERVERS = json.loads(SERVERS_JSON)
STATUS_CHANNEL_ID = 1583101120249602078
LOGO_URL = "https://cdn.discordapp.com/attachments/1510383206719819872/1583116335527886961/Untitled_design.png"
GLACIAL_COLOR = 0x7FDBFF

DISPLAY_NAMES = {
    "eventmap": "Event Map", "dragontopia": "Dragontopia", "scorched": "Scorched Earth",
    "genesis1": "Genesis 1", "ext": "Extinction", "lc": "Lost Colony", "center": "The Center",
    "aberration": "Aberration", "astraeos": "Astraeos", "val": "Valguero", "rag": "Ragnarok", "island": "The Island"
}

MAX_SLOTS = {
    "eventmap": 26, "dragontopia": 26, "scorched": 20, "genesis1": 20, "ext": 20, "lc": 20,
    "center": 26, "aberration": 20, "astraeos": 26, "val": 26, "rag": 20, "island": 20
}

# ========== INFO DATA ==========
INFO = {
    "custom_drops": {
        "title": "📦 Custom Drops",
        "description": (
            "**│ White Drops**\nFull Flak Kit, tools, Kibble and empty Cryopods\n"
            "**✦ White Ring Drops**\nSame but Higher BP %\n\n"
            "**│ Green Drops**\nMetal Building Kit\n"
            "**✦ Green Ring Drops**\nCrafting kit\n\n"
            "**│ Blue Drops**\nPVP Kit (shotgun, bolas, crossbow, ammo, Rockets)\n"
            "**✦ Blue Ring Drops**\nSame but Higher BP %\n\n"
            "**│ Purple Drops**\nRandom Dino Saddles\n"
            "**✦ Purple Ring Drops**\nSame but Higher BP % and Tek saddles\n\n"
            "**│ Yellow Drops**\nARB Bullets, Electronics, Silica Pearls\n"
            "**✦ Yellow Ring Drops**\nElement Shards, Black Pearls, Polymer\n\n"
            "**│ Red Drops**\n6 Random Chibis, Element\n"
            "**✦ Red Ring Drops**\nElement, Random Tek Suit piece, Tek Rep"
        )
    },
    "orbital_drops": {
        "title": "🛰️ Orbital Drops",
        "description": (
            "**Blue OSD**\nSaddles, Tek, Materials, Regular Weapons / BPs\n\n"
            "**Yellow OSD**\nSaddles, Tek Materials, Flak / Tek\n\n"
            "**Red OSD**\nSaddles / BPs, Tek / Riot BP%, Materials\n\n"
            "**Purple OSD**\nSaddles / BPs, Tek / Riot BP%, Materials"
        )
    },
    "modded_crafts": {
        "title": "🛠️ Modded Crafts",
        "description": (
            "**Simplified Recipes:**\n\n"
            "⬩➤ **Cement Paste** → Rocks\n"
            "⬩➤ **Electronics** → Silica Pearls\n"
            "⬩➤ **Gunpowder** → Sparkpowder\n"
            "⬩➤ **Polymer** → Cementing Paste\n"
            "⬩➤ **Sparkpowder** → Cement Paste"
        )
    },
    "bosses": {
        "title": "🦖 Bosses Drops",
        "description": (
            "**Gamma**\n• Black Pearl: 250-1000\n• Element: 250-1000\n• Tek + Metal: 1000-2500\n• Polymer: 250-1500\n*(Trophy & Flag included)*\n\n"
            "**Beta**\n• Black Pearl: 500-1500\n• Element: 500-1500\n• Tek + Metal: 1500-3000\n• Polymer: 500-2000\n*(Trophy & Flag included)*\n\n"
            "**Alpha**\n• Black Pearl: 1000-2500\n• Element: 1000-2500\n• Tek + Metal: 2500-3500\n• Polymer: 1000-2500\n*(Trophy & Flag included)*"
        )
    },
    "mods": {
        "title": "📜 Cluster Mod List",
        "description": (
            "• Helena\n• Cybers Structures\n• Pelayoris Cryop Storage\n• ARKomatic\n• ASE HatchFrames plus\n"
            "• Just want Cuddles\n• Tribute and Element transfer\n• Safe OSD & Element veins\n• Cheat Prevention\n"
            "• Der Dino Find\n• Awesome Spy Glass\n• ASA Bot companion\n• Tip4Serv Shop Mod\n• Magas Shop ingame\n"
            "• Solo farm mod\n• Creature Management tool\n• White Flag\n• Automated ARK\n• Dino Color tokens\n"
            "• World Builder\n• Helena Bot companion\n• Automated Dino Wipes\n• Player Renamer\n• FPS Bot Booster"
        )
    },
    "stats": {
        "title": "📊 Player & Dino Stats",
        "description": (
            "**Player Stats**\n• HP = **50x**\n• Stamina = **50x**\n• Oxygen = **50x**\n"
            "• Food = Does not go down\n• Water = Does not go down\n• Weight = **120x**\n"
            "• Damage = **15x**\n• Speed = **9x**\n• Fortitude = **100x**\n• Crafting = **100000x**\n\n"
            "**Tamed Dino Stats**\n• HP = **25x**\n• Stamina = **50x**\n• Weight = **10000x**\n"
            "• Damage = **15x**\n• Speed = **1.5x** *(enabled on all flying dinos)*"
        )
    },
    "nerfed_banned": {
        "title": "🚫 Nerfed & Banned Dinos",
        "description": (
            "**Nerfed Dinos**\n• Acros\n• Aureliax\n• Boaratos\n• Deinosuchus\n• Dreadnoughtus\n"
            "• Elderclaw\n• Gigadesmodus\n• Griffin *(slightly)*\n• Lumina\n"
            "• Magmasaur\n• Megachelon\n• Mek\n• Umbra\n• Veilwyn\n\n"
            "**Banned from Spawning / Using** *(for better performance)*\n"
            "• Compys\n• Ark Fish\n• Pegomastax\n• **Astrocetus (Space Whale)**"
        )
    }
}

# ========== RULES DATA (English) ==========
RULES = {
    "discord": {"title": "💬 Discord Rules", "description": "**1 • Player Registration**\nAll active players must register their in-game name and tribe name in the designated registration channel.\n\n**2 • Zero Tolerance Policy – Harassment & Hate**\nRacism, hate speech, discrimination, harassment, or targeted toxicity based on race, religion, gender, sexuality, nationality, or personal beliefs is strictly prohibited.\n\n**Punishment Scale:**\n• 1st Violation → Server Mute\n• 2nd Violation → 3-Day Temporary Ban\n• 3rd Violation → Permanent Ban\nStaff reserve the right to escalate punishments immediately for severe or repeated offenses.\n\n**3 • Channel Usage**\nPlease use channels for their intended purpose. Repeated misuse may result in a mute or further action.\n\n**4 • Community Conduct & Toxicity**\nCompetitive banter is expected and encouraged, but excessive salt, drama, or toxicity that negatively impacts the community will not be tolerated.\n\n**5 • Content Restrictions**\nNo NSFW, inappropriate, explicit, or highly offensive images, videos, memes, or links.\n\n**6 • Base Coordinates**\nDo not post or share another tribe’s base coordinates, screenshots of their builds, or any sensitive information in public channels.\n\n**7 • Support & Reporting**\nAll server issues, rule violations, complaints, and support requests must be handled through the ticket system.\n\n**8 • Privacy**\nSharing or leaking any personal information about other players is strictly forbidden.\n\n**9 • Spam & Flooding**\nNo spamming, message flooding, excessive tagging, or unnecessary caps.\n\n**10 • Player Recruitment**\nDo not intentionally invite players whose main purpose is to cause disruption, drama, or harm to the server.\n\n**11 • Respect Towards Staff**\nTreat staff with respect. Disrespect or backtalk will not be tolerated.\n\n• **Do not @ admins for any situation or tickets.**\n\n**Final Note:** These rules ensure a fun, competitive, and respectful environment. Staff decisions are final."},
    "general": {"title": "📜 Cluster General Rules", "description": "• No cheating, exploiting, or using unintended game mechanics.\n• No meshing or building inside the mesh.\n• No duplication of items, creatures, or resources.\n• **No box raiding.** Players may be boxed in (1x1), **tames must remain damageable**, (same goes to **Vehicles / Utility items / objects** — can't have structures on them or be used for raids).\n• No tunneling beneath enemy structures to bypass defenses.\n• Do not leave breeding creatures unattended. Excessive eggs, babies, or breeding clutter may be removed by staff.\n• Turrets may not be placed on boats, rafts, or creatures.\n• No insiding. Betraying your tribe or alliance for personal gain is prohibited.\n• Admin structures may not be damaged unless specifically designated as raid targets.\n• No Bob Raiding (let them be happy lol)\n\n• **One main account per player.** Alts are not allowed for extra tribe slots, extra White Flags, extra shop purchases, or extra PvP presence."},
    "tribe": {"title": "👥 Tribe & Alliance Rules", "description": "1. Maximum tribe size is **6 players**.\n2. Only **one alliance** is permitted.\n\n3. No tribe cycling or alliance cycling. A minimum **24-hour waiting period** is required before joining a new tribe or alliance.\n4. Tribe or alliance changes may not occur during, immediately before, or immediately after a raid. A **24-hour wait** is required after a raid ends before any tribe or alliance change.\n5. Tribe rosters must match the Tribe Registry.\n6. Tribe names, players, and alliances must be the same across all maps.\n7. No teaming with players or tribes outside of your registered alliance during raids, defenses, scouting, or PvP.\n8. Temporary alliances or “helping friends” during PvP is considered teaming and is not allowed.\n9. If any tribe name, players, or alliances change, they must be updated on the Tribe Registration."},
    "building": {"title": "🏰 Building & Base Rules", "description": "1. **Maximum of 4 bases per tribe across the entire cluster and 4 TPs per map.**\n2. After a raid is completed or abandoned, raid structures must be removed or converted into a legitimate base (or notify admin to wipe leftover spam).\n3. Purchased modded caves will be removed after you lose domination of the cave/area and cannot be replaced or refunded.\n4. Aggressive wandering creatures must be contained within a Dino Leash.\n5. Excessive spam that negatively impacts server performance must be removed if requested by staff.\n6. Structure spam is allowed (foundations only) in a moderated amount. Failure to control it may result in staff wiping the area to reduce lag.\n\n• **All uncryo’d dinos at base must be under leash, max of 5 dinos per leash.**\n\n• **If you are defending a modded entry with a dino, you must be riding the dino.** Do not block or exploit modded entries with dinos/creatures.\n\n• **TPs cannot be hidden inside enemy render, used to drop into someone else’s base, or placed in a way that bypasses cave/modded entries.**"},
    "whiteflag": {"title": "🏳️ White Flag Protection", "description": "1. White Flag protection lasts **7 days** and cannot be extended.\n2. White Flag only protects your **main base**.\n3. Players under White Flag may PvP but may **not participate in raids** until protection expires (or is ended by the tribe owner).\n4. Violating White Flag rules will result in immediate loss of protection.\n\n• **Tribes under White Flag can NOT place FOBs on any tribe until the grace period ends.**\n• **No tribe can place a FOB on tribes that are under White Flag until the grace period is done.**"},
    "pvp": {"title": "⚔️ PvP / Raid Rules", "description": "1. Third-party raiding is prohibited. Only the attacking and defending tribes/alliances may participate.\n\n2. **Alliances may participate in raids/defends if the tribe needs to equal numbers.**\n*(Example: if the tribe being attacked has 8 active players defending and you only have 4, your alliance may join to balance the numbers.)*\n\n3. Thralls are only allowed for PvE (bosses, exploring, etc.). They may not be used for raiding, defending, or PvP (small 1-2 man tribes may request admin permission).\n4. **Raft, zeppelin, cannons are not allowed during raids.**\n\n5. **Spam at FOB is allowed as long as it is to push to base. Foundations only.**\n6. Meks must not mesh unless clearing a meshed structure.\n7. Donations are not allowed mid-raid.\n8. Popcorning / uploading / destroying or taking loot during a raid is not allowed.\n\n• **CS Medical Stations** and **Home Sweet Home** may only be used for healing during **breeding**. They are **not** allowed during raids or defending.\n\n• **If you counter a FOB, you must take complete control of the raid.** Just destroying a FOB for fun or looking for PvP mid-raid **will count as third party.**\n\n• **Mass dino deployment during a raid to the point it affects server performance will not be allowed.**\n\n• **Using carts on dinos as extra protection during raids or defending is not allowed.**\n\n**FOB & Raid Rules**\n• **A FOB must stay active.** Active = soaking, destroying structures, killing players/tames, or clear tribe log activity.\n• **If a FOB has no activity for 24hrs, it becomes inactive and can be Admin AOE on request.**\n• **Only 1 active FOB per tribe per target base.**\n• **Once a raid ends, the FOB and all spam must be removed within 12 hrs.** Leaving permanent FOBs is not allowed.\n• **If your FOB is fully destroyed (or you pick it up / abandon it while under attack), you cannot place another FOB or start a new raid attempt on that same base for 24 hours.**\n• **Daily raid limit — 1 raid start per tribe per 24 hours.**\n• **No mid-raid tribe merges or “temporary” members.**\n• **Raiding the same tribe 3+ times in 7 days with no retaliation is considered griefing** (admin discretion + warning/wipe)."},
    "harvest": {"title": "🌾 Custom Harvest Zones Rules", "description": "「-✦ Custom Harvest Zones Rules ✦-」\n\n• No building permitted within a **30000 x 30000** range of the harvest zone.\n• TPs / FOBs are allowed within a **35000 x 35000** range, but **no turrets** are allowed.\n• **PvP is allowed** in these zones."},
    "rathole": {"title": "🕳️ Rat Hole Rules", "description": "• Building in known OP rat holes is strictly prohibited. This includes spots that are extremely hard or impossible to properly raid (such as the **Peli** rat hole and any similar mesh/underwater/tiny crevice spots).\n\n• Any structures placed in a banned rat hole will be wiped by staff. Repeat offenders will receive a strike.\n\n• **If unsure whether your spot is an illegal or legal rat hole, get in touch with admin on ticket for confirmation.**"},
    "donations": {"title": "💰 Donations Rules", "description": "• **All Sales Are Final** — No refunds once delivered (except clear technical errors on our side).\n• **Delivery Time** — Most packages arrive within 5–15 minutes. Open a ticket if not received within 30 minutes.\n• **One Character Only** — Purchased items are for one character only (unless character loss).\n• **No Reselling** of packages.\n\n**Cave Edits / Custom Entrances**\n• Permanent once placed.\n• You are responsible for providing correct location/details.\n• Cannot be moved or refunded after completion.\n• Abusing cave edits will result in removal + possible punishment.\n\n• Make sure you are on the correct character when purchasing.\n• Buying packages does not give immunity from server rules.\n• Any chargeback results in a permanent ban and loss of all items.\n• Need help? Open a support ticket.\n• Donations are not allowed mid-raid."},
    "extra": {"title": "📌 Extra Rules & Warning System", "description": "**Extra Rules**\n• Selling bases, creatures, items, tribe ownership, or services for real-world money is strictly prohibited.\n• Do not use World Builder volumes, doors, or edits to trap players, hide hitboxes, or create unraidable geometry.\n• Excessive carpet turrets or spam may be wiped by staff if not cleared by the tribe.\n\n**Warning & Strike System**\nㆍ **Verbal / Soft Warning** → Logged with Helena\nㆍ **1st Strike** → Official written warning + logged\nㆍ **2nd Strike** → Heavier restriction or temporary ban\nㆍ **3rd Strike** → Long ban or permanent\n\n**Minor** (Soft Warning / Strike 1)\nToxic chat, minor rule bending, ignoring admin once, leaving clutter after leaving tribe\n\n**Medium** (Strike 1 or 2)\nExcessive griefing, repeated toxicity, exploiting after warning, drama baiting, shop abuse\n\n**Severe** (Strike 2/3 or instant ban)\nRMT, duping, racism, ban evasion, IRL threats, intentionally crashing the server\n\n**Final Note:** Staff decisions are final."}
}

# (Spanish, French, and German RULES dictionaries go here — they are very long. 
#  For now, the bot will work with English. I can send the other languages in a follow-up if you need them.)

# ========== BOT ==========
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)
status_message = None

def send_rcon(server_name: str, command: str) -> str:
    if server_name not in SERVERS:
        return "OFFLINE"
    srv = SERVERS[server_name]
    try:
        with Client(srv["ip"], srv["port"], passwd=srv["password"], timeout=5) as client:
            response = client.run(command)
            return response if response else ""
    except Exception:
        return "OFFLINE"

def get_player_count(result: str) -> int:
    if not result or "OFFLINE" in result:
        return 0
    lines = [l for l in result.strip().split("\n") if l.strip() and "No Players" not in l]
    return len(lines)

async def build_status_embed():
    total_players = 0
    total_max = sum(MAX_SLOTS.values())
    online_count = 0
    map_lines = []
    for name in SERVERS.keys():
        display = DISPLAY_NAMES.get(name, name)
        max_slots = MAX_SLOTS.get(name, 20)
        result = await asyncio.to_thread(send_rcon, name, "ListPlayers")
        if "OFFLINE" in result:
            status_emoji = "🟠"
            players = 0
        else:
            status_emoji = "🟢"
            players = get_player_count(result)
            online_count += 1
            total_players += players
        map_lines.append(f"{status_emoji} 🇺🇸 **{display}** [{players}/{max_slots}]")
    embed = discord.Embed(title="GA50x Server Status & Info", color=0x00b4ff, timestamp=datetime.now(timezone.utc))
    embed.description = "\n".join(map_lines)
    embed.add_field(name="Total Population", value=f"**{total_players}/{total_max}**", inline=True)
    embed.add_field(name="Online Maps", value=f"**{online_count}/{len(SERVERS)}**", inline=True)
    embed.set_footer(text="Updates every 60 seconds • US NY")
    embed.set_thumbnail(url=LOGO_URL)
    return embed

@tasks.loop(seconds=60)
async def update_status():
    global status_message
    channel = bot.get_channel(STATUS_CHANNEL_ID)
    if not channel:
        return
    embed = await build_status_embed()
    if status_message is None:
        status_message = await channel.send(embed=embed)
    else:
        try:
            await status_message.edit(embed=embed)
        except:
            status_message = await channel.send(embed=embed)
            # ========== VIEWS ==========
def make_select(data, custom_id, placeholder, footer, options):
    class DynSelect(discord.ui.Select):
        def __init__(self):
            super().__init__(placeholder=placeholder, options=options, custom_id=custom_id)

        async def callback(self, interaction: discord.Interaction):
            item = data[self.values[0]]
            embed = discord.Embed(title=item["title"], description=item["description"], color=GLACIAL_COLOR)
            embed.set_footer(text=footer)
            await interaction.response.send_message(embed=embed, ephemeral=True)
    return DynSelect

InfoSelect = make_select(INFO, "glacial_info_select", "Choose a category...", "GA50X Cluster Info Bot", [
    discord.SelectOption(label="Custom Drops", value="custom_drops", emoji="📦"),
    discord.SelectOption(label="Orbital Drops", value="orbital_drops", emoji="🛰️"),
    discord.SelectOption(label="Modded Crafts", value="modded_crafts", emoji="🛠️"),
    discord.SelectOption(label="Bosses", value="bosses", emoji="🦖"),
    discord.SelectOption(label="Mods List", value="mods", emoji="📜"),
    discord.SelectOption(label="Player & Dino Stats", value="stats", emoji="📊"),
    discord.SelectOption(label="Nerfed & Banned Dinos", value="nerfed_banned", emoji="🚫"),
])

RULE_OPTIONS_EN = [
    discord.SelectOption(label="Discord Rules", value="discord", emoji="💬"),
    discord.SelectOption(label="General Rules", value="general", emoji="📜"),
    discord.SelectOption(label="Tribe & Alliance", value="tribe", emoji="👥"),
    discord.SelectOption(label="Building & Base", value="building", emoji="🏰"),
    discord.SelectOption(label="White Flag", value="whiteflag", emoji="🏳️"),
    discord.SelectOption(label="PvP / Raid Rules", value="pvp", emoji="⚔️"),
    discord.SelectOption(label="Harvest Zones", value="harvest", emoji="🌾"),
    discord.SelectOption(label="Rat Hole Rules", value="rathole", emoji="🕳️"),
    discord.SelectOption(label="Donations Rules", value="donations", emoji="💰"),
    discord.SelectOption(label="Extra + Strikes", value="extra", emoji="📌"),
]

RulesSelect = make_select(RULES, "glacial_rules_select", "Choose a rules category...", "GA50X • Rules", RULE_OPTIONS_EN)

class InfoView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(InfoSelect())

class RulesView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(RulesSelect())

# ========== NUKE CONFIRM ==========
class NukeConfirm(discord.ui.View):
    def __init__(self, server, tribe_id, author_id):
        super().__init__(timeout=30)
        self.server = server
        self.tribe_id = tribe_id
        self.author_id = author_id

    @discord.ui.button(label="Yes, Nuke Tribe", style=discord.ButtonStyle.danger)
    async def confirm(self, button: discord.ui.Button, interaction: discord.Interaction):
        if interaction.user.id != self.author_id:
            await interaction.response.send_message("Only the person who ran the command can confirm.", ephemeral=True)
            return
        await interaction.response.defer()
        cmd = f'ScriptCommand asabot nuketribe {self.tribe_id}'
        result = await asyncio.to_thread(send_rcon, self.server, cmd)
        await interaction.followup.send(f"**Tribe {self.tribe_id} has been nuked on {DISPLAY_NAMES.get(self.server, self.server)}**")
        self.stop()

    @discord.ui.button(label="Cancel", style=discord.ButtonStyle.secondary)
    async def cancel(self, button: discord.ui.Button, interaction: discord.Interaction):
        if interaction.user.id != self.author_id:
            await interaction.response.send_message("Only the person who ran the command can cancel.", ephemeral=True)
            return
        await interaction.response.send_message("Nuke cancelled.", ephemeral=True)
        self.stop()

# ========== EVENTS ==========
@bot.event
async def on_ready():
    print(f"Bot ready: {bot.user}")
    bot.add_view(InfoView())
    bot.add_view(RulesView())
    if not update_status.is_running():
        update_status.start()
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(e)

# ========== SLASH COMMANDS ==========
@bot.tree.command(name="pay", description="Show donation links")
async def pay(interaction: discord.Interaction):
    embed = discord.Embed(title="GA50x Donations", description="Support the cluster!", color=0x00b4ff)
    embed.add_field(name="PayPal", value="https://paypal.biz/lvfritzz18", inline=False)
    embed.add_field(name="Cash App", value="https://cash.app/$Fritzcg18", inline=False)
    embed.add_field(name="Venmo", value="https://venmo.com/u/Fritzao18", inline=False)
    embed.set_thumbnail(url=LOGO_URL)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="setup_panel", description="Post the Server Info panel")
@app_commands.checks.has_permissions(administrator=True)
async def setup_panel(interaction: discord.Interaction):
    embed = discord.Embed(title="❄️ GA50X CLUSTER INFO", description="Click the dropdown below to view server information.", color=GLACIAL_COLOR)
    await interaction.response.send_message(embed=embed, view=InfoView())

@bot.tree.command(name="rules", description="Post the rules panel (English)")
@app_commands.checks.has_permissions(administrator=True)
async def rules(interaction: discord.Interaction):
    embed = discord.Embed(title="❄️ GA50X RULES", description="Choose a category below.", color=GLACIAL_COLOR)
    await interaction.response.send_message(embed=embed, view=RulesView())

@bot.tree.command(name="players", description="List online players")
@app_commands.checks.has_permissions(administrator=True)
@app_commands.describe(server="Choose a map or Full Cluster")
@app_commands.choices(server=[
    app_commands.Choice(name="Full Cluster 🌐", value="all"),
    *[app_commands.Choice(name=DISPLAY_NAMES.get(n, n), value=n) for n in SERVERS.keys()]
])
async def players(interaction: discord.Interaction, server: str):
    await interaction.response.defer()
    if server == "all":
        output = "**Full Cluster Players**\n"
        for name in SERVERS.keys():
            display = DISPLAY_NAMES.get(name, name)
            result = await asyncio.to_thread(send_rcon, name, "ListPlayers")
            output += f"\n**{display}**\n```{result}```\n"
        await interaction.followup.send(output)
    else:
        result = await asyncio.to_thread(send_rcon, server, "ListPlayers")
        await interaction.followup.send(f"**Players on {DISPLAY_NAMES.get(server, server)}**\n```{result}```")

@bot.tree.command(name="broadcast", description="Send a broadcast message")
@app_commands.checks.has_permissions(administrator=True)
@app_commands.describe(server="Choose a map", message="Message to broadcast")
@app_commands.choices(server=[app_commands.Choice(name=DISPLAY_NAMES.get(n, n), value=n) for n in SERVERS.keys()])
async def broadcast(interaction: discord.Interaction, server: str, message: str):
    await interaction.response.defer()
    cmd = f'ScriptCommand asabot broadcast {message}'
    result = await asyncio.to_thread(send_rcon, server, cmd)
    await interaction.followup.send(f"**Broadcast sent to {DISPLAY_NAMES.get(server, server)}**")

@bot.tree.command(name="nuketribe", description="Nuke a tribe by ID")
@app_commands.checks.has_permissions(administrator=True)
@app_commands.describe(server="Choose a map", tribe_id="Tribe ID to nuke")
@app_commands.choices(server=[app_commands.Choice(name=DISPLAY_NAMES.get(n, n), value=n) for n in SERVERS.keys()])
async def nuketribe(interaction: discord.Interaction, server: str, tribe_id: str):
    view = NukeConfirm(server, tribe_id, interaction.user.id)
    await interaction.response.send_message(
        f"Are you sure you want to **nuke tribe {tribe_id}** on **{DISPLAY_NAMES.get(server, server)}**?\nThis cannot be undone.",
        view=view,
        ephemeral=True
    )

@bot.tree.command(name="servers", description="List configured servers")
async def list_servers(interaction: discord.Interaction):
    server_list = "\n".join(f"• {DISPLAY_NAMES.get(name, name)}" for name in SERVERS.keys())
    await interaction.response.send_message(f"**Available servers:**\n{server_list}")

bot.run(TOKEN)
