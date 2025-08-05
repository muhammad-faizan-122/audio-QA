def get_qa_prompt(transcription: str, queries: str) -> str:
    """
    prompt for question answering based on audio transcription.
    Args:
        lang (str): language of transcription.
        transcription (str): transcription of audio.
        queries (str): user queries.
    Returns:
        prompt (str): formatted prompt for question answering.
    """
    #     prompt = f"""You are expert in answering the user queries. \
    # Give audio transcription, your task is to answer user queries through the point correctly.
    # Follow given Instructions:
    # - Understand the transcription carefully, it may contain issues due to ASR.
    # - If any of user's query answer not exist in transcription, do not generate the wrong answer.
    # transcription: {transcription}
    # user queries: {queries}"""
    prompt = (
        f"Here is the transcription of an audio:\n\n{transcription}\n\n"
        f"Based on this, answer the following question:\n{queries}"
    )
    return prompt
