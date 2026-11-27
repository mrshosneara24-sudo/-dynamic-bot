import discord
from discord.ext import commands
import os, json

OWNER_ID = 1468892543532925028
PERMANENT_PREFIX = "."

# ---------- SAVE SYSTEM ----------
def load_noprefix():
    if not os.path.exists("noprefix.json"): return []
    try:
        with open("noprefix.json") as f: return json.load(f)
    except: return []
def save_noprefix(d):
    with open("noprefix.json", "w") as f: json.dump(d, f)
def load_profile():
    if not os.path.exists("profile.json"):
        return {"bio": "𝐃𝐘𝐍𝐀𝐌𝐈𝐂 - Red Luxury | Made for fflk_dark"}
    try:
        with open("profile.json") as f: return json.load(f)
    except: return {"bio": "𝐃𝐘𝐍𝐀𝐌𝐈𝐂 - Made for fflk_dark"}
def save_profile(d):
    with open("profile.json", "w") as f: json.dump(d, f)

noprefix_users = load_noprefix()
profile_data = load_profile()
bot = commands.Bot(command_prefix=PERMANENT_PREFIX, intents=discord.Intents.all(), help_command=None)

# ---------- ONLY DYNAMIC EMOJI ----------
E = {
    "owner": "<:dynamic_owner:1575727093529055386>",
    "crown": "<:dynamic_owner:1575727093529055386>",
    "tool": "<:dynamic_tool:1575727090546901012>",
    "ticket": "<:dynamic_ticket:1575727054119248054>",
    "shield": "<:dynamic_shield:1575727032959238344>",
    "arrow": "<:dynamic_arrow:1575727008967696524>",
    "bot": "<:dynamic_bot:1575726986448605324>",
    "success": "<:dynamic_success:1575726949685530736>",
    "error": "<:dynamic_error:1575726926616596581>",
    "gift": "<:dynamic_gift:1575726887743918181>",
    "game": "<:dynamic_game:1575726865774022706>",
    "music": "<:dynamic_music:1575726747096322049>",
    "welcome": "<:dynamic_welcome:1575726490228891678>",
    "hammer": "<:dynamic_hammer:1575726385698312283>",
    "mod": "<:dynamic_mod:1575726202830979142>",
}
def get_emoji(k): return E.get(k, E["bot"])
def PE(name, id): return discord.PartialEmoji(name=name, id=id)

EMOJI_OBJ = {
    "bot": PE("dynamic_bot", 1575726986448605324),
    "shield": PE("dynamic_shield", 1575727032959238344),
    "hammer": PE("dynamic_hammer", 1575726385698312283),
    "tool": PE("dynamic_tool", 1575727090546901012),
    "welcome": PE("dynamic_welcome", 1575726490228891678),
    "gift": PE("dynamic_gift", 1575726887743918181),
    "game": PE("dynamic_game", 1575726865774022706),
    "music": PE("dynamic_music", 1575726747096322049),
    "ticket": PE("dynamic_ticket", 1575727054119248054),
    "crown": PE("dynamic_owner", 1575727093529055386),
}

def is_owner():
    async def p(ctx):
        if ctx.author.id != OWNER_ID:
            await ctx.send(embed=discord.Embed(description=f"{get_emoji('error')} **Only 𝐃𝐘𝐍𝐀𝐌𝐈𝐂 Owner can use this!**", color=0xFF0000))
            return False
        return True
    return commands.check(p)

MODULES = {
    "security": {"title": "Security", "desc": "Server ke safe rakhar command", "cmds": "`.antiraid on/off`\n`.antilink on/off`\n`.antispam on/off`\n`.lockdown` / `.unlock`"},
    "moderation": {"title": "Moderation", "desc": "Member manage korar command", "cmds": "`.ban @user`\n`.kick @user`\n`.mute @user`\n`.unmute @user`\n`.warn @user`\n`.purge [amount]`"},
    "utility": {"title": "Utility", "desc": "Kajer command", "cmds": "`.ping`\n`.avatar @user`\n`.serverinfo`\n`.userinfo @user`\n`.prefix`"},
    "welcomer": {"title": "Welcomer", "desc": "Welcome system", "cmds": "`.setwelcome #channel`\n`.welcome-test`"},
    "giveaway": {"title": "Giveaway", "desc": "Giveaway command", "cmds": "`.gstart [time] [winners] [prize]`\n`.gend [msg-id]`\n`.greroll [msg-id]`"},
    "fun": {"title": "Fun & Games", "desc": "Moja korar command", "cmds": "`.meme`\n`.8ball [question]`\n`.coinflip`\n`.rps @user`"},
    "music": {"title": "Music & Voice", "desc": "Music command", "cmds": "`.play [song]`\n`.stop`\n`.skip`\n`.queue`"},
    "ticket": {"title": "Ticket", "desc": "Ticket system", "cmds": "`.ticket-setup #channel`\n`.ticket-close`"},
    "owner": {"title": "Owner", "desc": "Sudhu fflk_dark er jonno", "cmds": "`.owner`\n`.addnoprefix @user`\n`.removenoprefix @user`\n`.noprefixlist`\n`.setavatar` + pic\n`.setserveravatar` + pic\n`.setnick [nam]`\n`.setname [nam]`\n`.setbio [bio]`\n`.setstatus [text]`\n`.servers`\n`.shutdown`"},
}

# ---------- DROPDOWN - ONLY DYNAMIC EMOJI ----------
class HelpSelect(discord.ui.Select):
    def __init__(self):
        options = [
            discord.SelectOption(label="Home", value="home", description="Main Help", emoji=EMOJI_OBJ["bot"]),
            discord.SelectOption(label="Security", value="security", description="Security commands", emoji=EMOJI_OBJ["shield"]),
            discord.SelectOption(label="Moderation", value="moderation", description="Moderation commands", emoji=EMOJI_OBJ["hammer"]),
            discord.SelectOption(label="Utility", value="utility", description="Utility commands", emoji=EMOJI_OBJ["tool"]),
            discord.SelectOption(label="Welcomer", value="welcomer", description="Welcomer commands", emoji=EMOJI_OBJ["welcome"]),
            discord.SelectOption(label="Giveaway", value="giveaway", description="Giveaway commands", emoji=EMOJI_OBJ["gift"]),
            discord.SelectOption(label="Fun & Games", value="fun", description="Fun commands", emoji=EMOJI_OBJ["game"]),
            discord.SelectOption(label="Music & Voice", value="music", description="Music commands", emoji=EMOJI_OBJ["music"]),
            discord.SelectOption(label="Ticket", value="ticket", description="Ticket commands", emoji=EMOJI_OBJ["ticket"]),
            discord.SelectOption(label="Owner", value="owner", description="Owner only", emoji=EMOJI_OBJ["crown"]),
        ]
        super().__init__(placeholder="Select Module...", min_values=1, max_values=1, options=options)
    async def callback(self, interaction: discord.Interaction):
        val = self.values[0]
        if val == "home":
            await interaction.response.edit_message(embed=make_home_embed(), view=HelpView())
            return
        data = MODULES.get(val)
        embed = discord.Embed(title=data["title"], description=data["desc"], color=0xFF0000)
        embed.add_field(name="__Commands__", value=data["cmds"], inline=False)
        embed.set_footer(text=f"𝐃𝐘𝐍𝐀𝐌𝐈𝐂 • {data['title']} • Prefix: {PERMANENT_PREFIX}")
        await interaction.response.edit_message(embed=embed, view=HelpView())

class HelpView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=120)
        self.add_item(HelpSelect())

# ---------- ONLY DYNAMIC ON TOP ----------
def make_home_embed():
    sh = get_emoji('shield'); ar = get_emoji('arrow'); bt = get_emoji('bot')
    hm = get_emoji('hammer'); tl = get_emoji('tool'); wl = get_emoji('welcome')
    gf = get_emoji('gift'); gm = get_emoji('game'); ms = get_emoji('music')
    tk = get_emoji('ticket'); cr = get_emoji('crown')
    embed = discord.Embed(description=f"**> Start 𝐃𝐘𝐍𝐀𝐌𝐈𝐂 Today**\n**> Bio:** {profile_data['bio']}\n**> Prefix:** `{PERMANENT_PREFIX}` (Permanent)\n**> Owner + VIP: No Prefix**", color=0x0B0B0B)
    if bot.user and bot.user.avatar: embed.set_author(name="𝐃𝐘𝐍𝐀𝐌𝐈𝐂", icon_url=bot.user.avatar.url)
    f = f"{sh} {ar} **Security**\n{bt} {ar} **Automoderation**\n{hm} {ar} **Moderation**\n{tl} {ar} **Utility**\n{wl} {ar} **Welcomer**\n{gf} {ar} **Giveaway**\n{gm} {ar} **Fun & Games**\n{ms} {ar} **Music & Voice**\n{tk} {ar} **Ticket**\n{cr} {ar} **Owner**"
    embed.add_field(name="__Main Features__", value=f, inline=False)
    embed.add_field(name="__Kivabe Dekhba?__", value=f"{ar} Niche **Select Module** e chap de!", inline=False)
    embed.set_footer(text="𝐃𝐘𝐍𝐀𝐌𝐈𝐂 • Red Luxury • Made for fflk_dark")
    return embed

@bot.event
async def on_ready():
    print(f"𝐃𝐘𝐍𝐀𝐌𝐈𝐂 Online - {bot.user}")
    try: await bot.tree.sync()
    except Exception as e: print(e)

@bot.event
async def on_message(message):
    if message.author.bot: return
    if message.author.id == OWNER_ID or message.author.id in noprefix_users:
        first = message.content.lower().split()[0] if message.content.split() else ""
        if first in ["help","ping","prefix","owner","servers","shutdown","addnoprefix","removenoprefix","noprefixlist","setavatar","setserveravatar","setnick","setname","setbio","setstatus","resetserveravatar"]:
            message.content = PERMANENT_PREFIX + message.content
            await bot.process_commands(message); return
    await bot.process_commands(message)

@bot.command(name="help")
async def help_cmd(ctx): await ctx.send(embed=make_home_embed(), view=HelpView())
@bot.tree.command(name="help", description="Show 𝐃𝐘𝐍𝐀𝐌𝐈𝐂 Help Menu")
async def slash_help(interaction: discord.Interaction): await interaction.response.send_message(embed=make_home_embed(), view=HelpView())
@bot.command(name="ping")
async def ping_cmd(ctx): await ctx.send(f"{get_emoji('bot')} Pong! {round(bot.latency*1000)}ms {get_emoji('success')}")
@bot.command(name="prefix")
async def prefix_cmd(ctx): await ctx.send(f"{get_emoji('tool')} Prefix: `{PERMANENT_PREFIX}` - Permanent {get_emoji('shield')}")
@bot.command(name="owner")
@is_owner()
async def owner_cmd(ctx):
    embed = discord.Embed(title=f"{get_emoji('crown')} 𝐃𝐘𝐍𝐀𝐌𝐈𝐂 Owner Panel", description=f"{get_emoji('arrow')} Sudhu tumi - fflk_dark", color=0xFF0000)
    embed.add_field(name=f"{get_emoji('mod')} No Prefix Manage", value=f"{get_emoji('arrow')} `addnoprefix @user`\n{get_emoji('arrow')} `removenoprefix @user`\n{get_emoji('arrow')} `noprefixlist`", inline=False)
    embed.add_field(name=f"{get_emoji('tool')} Profile Change", value=f"{get_emoji('arrow')} `setavatar` + image\n{get_emoji('arrow')} `setserveravatar` + image\n{get_emoji('arrow')} `setnick NotunNam`\n{get_emoji('arrow')} `setname NotunNam`\n{get_emoji('arrow')} `setbio Bio`\n{get_emoji('arrow')} `setstatus Text`", inline=False)
    await ctx.send(embed=embed)
@bot.command(name="addnoprefix")
@is_owner()
async def add_noprefix(ctx, user: discord.User):
    global noprefix_users
    if user.id in noprefix_users:
        await ctx.send(f"{get_emoji('error')} {user.mention} er already No Prefix ase!"); return
    noprefix_users.append(user.id); save_noprefix(noprefix_users)
    await ctx.send(f"{get_emoji('success')} {get_emoji('crown')} **{user.mention} ke No Prefix deya hoise!**")
@bot.command(name="removenoprefix")
@is_owner()
async def remove_noprefix(ctx, user: discord.User):
    global noprefix_users
    if user.id not in noprefix_users:
        await ctx.send(f"{get_emoji('error')} {user.mention} er No Prefix nai!"); return
    noprefix_users.remove(user.id); save_noprefix(noprefix_users)
    await ctx.send(f"{get_emoji('success')} {user.mention} er No Prefix kere neya hoise.")
@bot.command(name="noprefixlist")
@is_owner()
async def noprefix_list(ctx):
    if not noprefix_users:
        await ctx.send(f"{get_emoji('error')} Karo No Prefix nai."); return
    desc = "".join([f"{get_emoji('arrow')} {(bot.get_user(uid).name if bot.get_user(uid) else uid)} - `{uid}`\n" for uid in noprefix_users])
    await ctx.send(embed=discord.Embed(title=f"{get_emoji('crown')} No Prefix Users", description=desc, color=0x0B0B0B))
@bot.command(name="servers")
@is_owner()
async def servers_cmd(ctx):
    desc = "".join([f"{get_emoji('arrow')} **{g.name}** - `{g.id}` - {g.member_count} members\n" for g in bot.guilds])
    await ctx.send(embed=discord.Embed(title=f"{get_emoji('bot')} Bot ase {len(bot.guilds)} ta server e", description=desc[:2000], color=0x0B0B0B))
@bot.command(name="shutdown")
@is_owner()
async def shutdown_cmd(ctx):
    await ctx.send(f"{get_emoji('crown')} 𝐃𝐘𝐍𝐀𝐌𝐈𝐂 shutting down... Bye Owner! {get_emoji('bot')}")
    await bot.close()
@bot.command(name="setavatar")
@is_owner()
async def set_avatar(ctx):
    if not ctx.message.attachments:
        await ctx.send(f"{get_emoji('error')} **Image attach koro!**"); return
    try:
        img = await ctx.message.attachments[0].read()
        await bot.user.edit(avatar=img)
        await ctx.send(f"{get_emoji('success')} **Global Avatar change hoye gese!**")
    except Exception as e: await ctx.send(f"{get_emoji('error')} Hoynai: {e}")
@bot.command(name="setserveravatar")
@is_owner()
async def set_server_avatar(ctx):
    if not ctx.message.attachments:
        await ctx.send(f"{get_emoji('error')} **Image attach koro!**"); return
    try:
        img = await ctx.message.attachments[0].read()
        await ctx.guild.me.edit(avatar=img)
        await ctx.send(f"{get_emoji('success')} **Sudhu `{ctx.guild.name}` er jonno Avatar change hoise!**")
    except Exception as e: await ctx.send(f"{get_emoji('error')} Hoynai: {e}")
@bot.command(name="setnick")
@is_owner()
async def set_nick(ctx, *, new_nick: str):
    try:
        await ctx.guild.me.edit(nick=new_nick)
        await ctx.send(f"{get_emoji('success')} **Ei server e nam:** `{new_nick}`")
    except Exception as e: await ctx.send(f"{get_emoji('error')} Hoynai: {e}")
@bot.command(name="setname")
@is_owner()
async def set_name(ctx, *, new_name: str):
    try:
        await bot.user.edit(username=new_name)
        await ctx.send(f"{get_emoji('success')} **Global nam:** `{new_name}`")
    except Exception as e: await ctx.send(f"{get_emoji('error')} Hoynai: {e}")
@bot.command(name="setbio")
@is_owner()
async def set_bio(ctx, *, new_bio: str):
    global profile_data
    profile_data["bio"] = new_bio; save_profile(profile_data)
    await ctx.send(f"{get_emoji('success')} **Bio save:**\n{get_emoji('arrow')} {new_bio}")
@bot.command(name="setstatus")
@is_owner()
async def set_status(ctx, *, text: str):
    await bot.change_presence(activity=discord.Game(name=text))
    await ctx.send(f"{get_emoji('success')} **Status:** Playing `{text}`")
@bot.command(name="resetserveravatar")
@is_owner()
async def reset_server_avatar(ctx):
    await ctx.guild.me.edit(avatar=None)
    await ctx.send(f"{get_emoji('success')} **Ei server er avatar reset.**")

bot.run(os.getenv("TOKEN"))
