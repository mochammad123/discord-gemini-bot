"""This module is the main entry point for the application."""

import os

import discord
from dotenv import load_dotenv
from google.genai import errors as genai_errors

from ai_service import ask_gemini

load_dotenv()

DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN")

if not DISCORD_BOT_TOKEN:
    raise RuntimeError("DISCORD_BOT_TOKEN is not set")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot aktif sebagai {client.user}")


@client.event
async def on_message(message: discord.Message):
    if message.author == client.user:
        return

    if message.content.startswith("!ai"):
        prompt = message.content.replace("!ai", "", 1).strip()

        if not prompt:
            await message.reply("Please provide a message after the !ai command.")
            return

        async with message.channel.typing():
            try:
                answer = ask_gemini(prompt)
                await message.reply(answer[:2000])
            except genai_errors.APIError as error:
                print(f"Error: {error}")
                await message.reply("An error occurred while processing your request. Please try again later.")

client.run(DISCORD_BOT_TOKEN)
