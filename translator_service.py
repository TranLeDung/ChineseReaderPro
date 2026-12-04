import requests

from services.translation_cache_service import (
    load_cache,
    save_cache
)


def translate_to_vi(text):

    cache = load_cache()

    if text in cache:

        return cache[text]

    try:

        url = (
            "https://api.mymemory.translated.net/get"
        )

        params = {

            "q": text,

            "langpair": "zh-CN|vi"

        }

        response = requests.get(
            url,
            params=params,
            timeout=20
        )

        data = response.json()

        result = data[
            "responseData"
        ][
            "translatedText"
        ]

        cache[text] = result

        save_cache(cache)

        return result

    except Exception as e:

        return (
            f"⚠ Lỗi dịch: {e}"
        )