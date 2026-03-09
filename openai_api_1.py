from openai import OpenAI

client = OpenAI(api_key="<API_KEY>")

response = client.chat.completions.create(
	model="gpt-4o-mini",
	messages=[{"role":"user", "content":"One word answer please, capital of India"}]
) 

print(response)
print(response.choices[0].message.content)



"""
ChatCompletion(
    id='chatcmpl-DHtf6ftSFdftut6t645rtfyDFG',
    object='chat.completion',
    created=1773045385,
    model='gpt-4o-mini-2024-07-18',
    service_tier='default',
    system_fingerprint='fp_a1ddba3226',
    choices=[
        Choice(
            index=0,
            finish_reason='stop',
            logprobs=None,
            message=ChatCompletionMessage(
                role='assistant',
                content='Delhi',
                refusal=None,
                annotations=[],
                audio=None,
                function_call=None,
                tool_calls=None
            )
        )
    ],
    usage=CompletionUsage(
        prompt_tokens=15,
        completion_tokens=1,
        total_tokens=16,
        completion_tokens_details=CompletionTokensDetails(
            accepted_prediction_tokens=0,
            audio_tokens=0,
            reasoning_tokens=0,
            rejected_prediction_tokens=0
        ),
        prompt_tokens_details=PromptTokensDetails(
            audio_tokens=0,
            cached_tokens=0
        )
    )
)
"""