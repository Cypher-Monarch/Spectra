# Imports
import discord
from discord import app_commands
from discord.ext import commands


class Help(commands.Cog):  # Links the command file to the command handler
    def __init__(self, bot):  # initalises the bot to itself
        self.bot = bot

    @commands.Cog.listener()  # Registers a listener for events (enables the cog to respond to Discord events)
    async def on_ready(self):
        print(
            "Help loaded"
        )  # This one is just for confirming that the command has been loaded (Prints it in terminal itself)

    @app_commands.command(
        name="help", description="A list of all commands"
    )  # The bot is initialised to command /help
    async def help(
        self, interaction: discord.Interaction
    ):  # The parameters are basically the bot initialisation and the location of interaction with the bot
        Commands = """
`/calc`: Calculator on discord!
`/cf`: Sends a random chemical formula!
`/cypher`: Encodes your message into a super secret code!
`/decypher`: Decodes your message using a super secret code!
`/color`: Sends random color in hex or rgb format!
`/everything`: A little bit of everything in one command!
`/font`: Generate a fancier font through your input!
`/food`: Generate a random food item based on a nutrient you want!
`/img`: Random image based on number input!
`/info`: About the developers of the bot!
`/iss`: Sends the geological location, of the ISS!
`/music`: Sends a random music genre!
`/nasa`: Sends NASA's "A Picture of the Day"!
`/password`: Generate a random password!
`/ping`: Sends the bot ping!
`/quote`: Sends a random quote!
`/rev`: Reverses a user-provided string!
`/s-info`: Provides information of the server!
`/tv`: Random TV series!
`/wiki`: Sends random Wikipedia article!
"""

        embed = discord.Embed(
            title="< All commands >",
            description=f"{Commands}",
            color=discord.Color(0xA76BCF),
        )  # Created an embedded message
        await interaction.response.send_message(
            embed=embed
        )  # Sends the variable "embed" in an embedded message


async def setup(
    bot,
):  # Marks the end of the command and adds it to a folder called _pycache_
    await bot.add_cog(Help(bot))
