import edge_tts
import tempfile


VOICE = "zh-CN-XiaoxiaoNeural"


async def create_audio(
    text,
    rate="+0%"
):

    temp_file = tempfile.NamedTemporaryFile(
        suffix=".mp3",
        delete=False
    )

    path = temp_file.name

    temp_file.close()

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate=rate
    )
    print("BEFORE SAVE")
    try:

        await communicate.save(path)

    except Exception as e:

        print("EDGE TTS ERROR =", e)

        raise

    print("AFTER SAVE")
   
    print("MP3 FILE =", path)

    return path