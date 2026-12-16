from zcord.models import VoiceState

VOICE_STATE = {
    "channel_id": "157733188964188161",
    "user_id": "80351110224678912",
    "session_id": "90326bd25d71d39b9ef95b299e3872ff",
    "deaf": False,
    "mute": False,
    "self_deaf": False,
    "self_mute": True,
    "suppress": False,
    "request_to_speak_timestamp": "2021-03-31T18:45:31.297561+00:00",
}


def test_voice_state_serialization():
    d = VoiceState._from_payload(VOICE_STATE)

    assert d._to_payload() == VOICE_STATE
