import azure.cognitiveservices.speech as speechsdk

from config import VOICE, AZURE_SPEECH_KEY, AZURE_SPEECH_REGION





def synthesize_ipa(
        speech_config,
        text,
        ssml,
        output_file,
        debug=False):

    audio_config = speechsdk.audio.AudioOutputConfig(
        filename=output_file
    )

    synthesizer = speechsdk.SpeechSynthesizer(
        speech_config=speech_config,
        audio_config=audio_config
    )


    # ===== 关键调用 =====
    result = synthesizer.speak_ssml_async(ssml).get()

    # ===== 1. 判断是否成功 =====
    if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
        if debug:
            print(f"[OK] {text}")
        return True

    # ===== 2. 处理失败 =====
    elif result.reason == speechsdk.ResultReason.Canceled:

        cancellation = result.cancellation_details
        print(f"[ERROR] {text}")
        if cancellation:
            print(f"Reason: {cancellation.reason}")
            print(f"ErrorCode: {cancellation.error_code}")
            print(f"Details: {cancellation.error_details}")
        else:
            print(f"Reason: {result.reason}")

        return False

    else:
        print(f"[UNKNOWN ERROR] {text}, reason={result.reason}")
        return False

    
# def synthesize_ipa(
#         text,
#         ipa,
#         output_file):

#     ssml = f"""
# <speak version="1.0"
# xmlns="http://www.w3.org/2001/10/synthesis">

# <voice name="{VOICE}">
# <phoneme alphabet="ipa"
# ph="{ipa}">
# {text}
# </phoneme>
# </voice>

# </speak>
# """

#     audio_config = (
#         speechsdk.audio.AudioOutputConfig(
#             filename=output_file
#         )
#     )

#     synthesizer = (
#         speechsdk.SpeechSynthesizer(
#             speech_config=speech_config,
#             audio_config=audio_config
#         )
#     )

#     synthesizer.speak_ssml_async(
#         ssml
#     ).get()

def synthesize_segment(text, ipa, output_file):

    speech_config = speechsdk.SpeechConfig(
        subscription=AZURE_SPEECH_KEY,
        region=AZURE_SPEECH_REGION
    )
    speech_config.speech_synthesis_voice_name = VOICE

    if ipa:
        ssml = f"""
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis">
    <voice name="{VOICE}">
        <phoneme alphabet="ipa" ph="{ipa}">{text}</phoneme>
    </voice>
</speak>
"""
    else:
        ssml = f"""
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis">
    <voice name="{VOICE}">{text}</voice>
</speak>
"""

    synthesize_ipa(speech_config, text, ssml, output_file)