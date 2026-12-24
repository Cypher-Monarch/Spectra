# Imports
import asyncio
from html.parser import HTMLParser

import discord
import requests
from discord import app_commands
from discord.ext import commands

"""
<Complete overhaul | @noxlux>
Since early December 2026, APOD changed their system, so requests can be made without API keys.
However, requests are now in an HTML format.
Thus a helper class: DiscordHTMLParser purges the tags while keeping hyperlinks intact.

──███▅▄▄▄▄▄▄▄▄▄
─██▐████████████
▐█▀████████████▌▌
▐─▀▀▀▐█▌▀▀███▀█─▌
▐▄───▄█───▄█▌▄█
(addressed the elephant in the room)
"""


class DiscordHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.links = []

    # Separate <br> and <p> from <a> tags
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href", "")
            self.links.append(href)
            self.parts.append("[")
        elif tag in {"br", "p"}:
            self.parts.append("\n")

    def handle_data(self, data):
        self.parts.append(data)

    # Create markdown-ready linked-text
    def handle_endtag(self, tag):
        if tag == "a" and self.links:
            href = self.links.pop()
            if href.startswith(("https://", "http://")):
                self.parts.append(f"]({href})")
            else:
                self.parts.append("]")
        elif tag == "p":
            self.parts.append("\n")


def html_to_discord_markdown(value: str) -> str:
    parser = DiscordHTMLParser()
    parser.feed(value)
    return "".join(parser.parts).strip()


# Definition of a class named Nasa
class Nasa(commands.Cog):  # Links the command file to the command handler
    def __init__(self, bot):  # Initalises the bot to itself
        self.bot = bot

    @commands.Cog.listener()  # Registers a listener for events (enables the cog to respond to Discord events)
    async def on_ready(
        self,
    ):  # This one is just for confirming that the command has been loaded (Prints it in terminal itself)
        print("NASA loaded")

    @app_commands.command(
        name="nasa", description="Sends NASA's Picture of the Day!"
    )  # The bot is initialised to command /nasa
    async def nasa(
        self, interaction: discord.Interaction
    ):  # The parameters are basically the bot initialisation and the location of interaction with the bot
        url = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"
        try:
            response = await asyncio.to_thread(
                requests.get,
                url,
                params={"per_page": 1},
                timeout=15,
            )
            response.raise_for_status()
            entries = response.json()

            if not entries:
                raise ValueError("NASA returned no APOD entries")

            apod = entries[0]
        except (requests.RequestException, ValueError) as error:
            print(f"NASA APOD request failed: {error}")
            await interaction.response.send_message(
                "I couldn't get today's NASA picture. Please try again later.",
                ephemeral=True,
            )
            return

        title = apod.get("title", "NASA Astronomy Picture of the Day")
        date = apod.get("date", "")
        explanation = html_to_discord_markdown(
            apod.get("explanation", "No explanation provided.")
        )
        media_type = apod.get("media_type")
        post_url = apod.get("permalink") or apod.get("url")

        embed = discord.Embed(
            title=f"{title} — {date}",
            description=explanation[:4000],
            color=discord.Color.blurple(),
            url=post_url,
        )

        if media_type == "image":
            image_url = apod.get("hdurl")
            if image_url:
                embed.set_image(url=image_url)
        elif post_url:
            embed.add_field(
                name="View today's APOD", value=f"[Open on NASA]({post_url})"
            )

        await interaction.response.send_message(embed=embed)


async def setup(
    bot,
):  # Marks the end of the command and adds it to a folder called _pycache_
    await bot.add_cog(Nasa(bot))
