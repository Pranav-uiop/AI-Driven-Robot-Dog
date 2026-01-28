# /home/pranav/Programs/EVE/src/agent/functions.py
import asyncio
import datetime
import os
import smtplib
import ssl
import sys
from typing import Any

from dotenv import load_dotenv

from ..raspberry import RaspberryPiController

controller = RaspberryPiController()

from livekit.agents import (
    Agent,
    RunContext,
    function_tool,
)

from .prompts import INSTRUCTIONS

load_dotenv()


class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions=INSTRUCTIONS,
        )

    @function_tool()
    async def sendEmail(self, context: RunContext, subject: str, body: str) -> str:
        """
        Sends an email with the given subject and body.

        Args:
            subject (str): The subject of the email.
            body (str): The body of the email.

        Returns:
            str: A message indicating that the email was sent successfully or an error message.
        """
        port = int(os.environ.get("PORT", 465))  # Default to 465 if not set
        smtp_server = os.environ.get(
            "smtp_server", "smtp.gmail.com"
        )  # Default to gmail if not set
        sender_email = os.environ.get("SENDER_EMAIL")
        receiver_email = os.environ.get("RECEIVER_EMAIL")
        password = os.environ.get("PASSWORD")

        if not sender_email or not receiver_email or not password:
            return "Error: Email credentials or recipient not configured. Please set SENDER_EMAIL, RECEIVER_EMAIL, and PASSWORD environment variables."

        message = f"Subject: {subject}\n\n{body}"

        try:
            sslContext = ssl.create_default_context()
            with smtplib.SMTP_SSL(smtp_server, port, context=sslContext) as server:
                server.login(sender_email, password)
                server.sendmail(sender_email, receiver_email, message)
            return "Email sent successfully!"
        except smtplib.SMTPAuthenticationError:
            return "Error: SMTP authentication failed. Please check your email and password."
        except smtplib.SMTPException as e:
            return f"Error sending email: {e}"
        except Exception as e:
            return f"An unexpected error occurred: {e}"

    @function_tool()
    async def wave(self, context: RunContext) -> str:
        """
        Wave to the user

        Args:
            None

        Returns:
            str: A message indicating that the wave was successful.
        """
        await asyncio.create_task(self._wave())
        return "Hello!"

    async def _wave(self):
        controller.setAngle(2, 45, delay=0.2)

        for angle in range(0, 15, 5):
            controller.setAngle(3, angle, delay=0.2)

        for i in range(3):
            controller.setAngle(2, 0, delay=0.2)
            await asyncio.sleep(0.2)
            controller.setAngle(2, 45, delay=0.2)
            await asyncio.sleep(0.2)

        return "Heyy!"
