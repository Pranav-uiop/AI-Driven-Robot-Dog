import logging

from dotenv import load_dotenv
from google.genai import types
from livekit import agents, rtc
from livekit.agents import AgentServer, AgentSession, room_io
from livekit.plugins import google, noise_cancellation, silero
from livekit.plugins.turn_detector.multilingual import MultilingualModel

from .functions import Assistant

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

server = AgentServer()


@server.rtc_session()
async def my_agent(ctx: agents.JobContext):
    session = AgentSession(
        llm=google.realtime.RealtimeModel(
            voice="Aoede",
            temperature=0.8,
            thinking_config=types.ThinkingConfig(include_thoughts=False),
        ),
    )

    agent = Assistant()
    await session.start(
        room=ctx.room,
        agent=agent,
        room_options=room_io.RoomOptions(
            audio_input=room_io.AudioInputOptions(
                noise_cancellation=lambda params: noise_cancellation.BVCTelephony()
                if params.participant.kind == rtc.ParticipantKind.PARTICIPANT_KIND_SIP
                else noise_cancellation.BVC(),
            ),
            video_input=True,
        ),
    )

    await session.generate_reply(
        instructions="Greet the user and offer your assistance."
    )
    await agent._wave()


if __name__ == "__main__":
    agents.cli.run_app(server)
