
## Formula

```
total tokens = input + thinking + output
```

| Part | Field in `response.usage_metadata` | Meaning |
|---|---|---|
| input | `prompt_token_count` | your prompt and any files |
| thinking | `thoughts_token_count` | the model's hidden reasoning |
| output | `candidates_token_count` | the reply you see |
| total | `total_token_count` | all of the above |

To turn tokens into cost, using the prices per 1 million tokens for your model:

```
cost = (input * input price + (thinking + output) * output price) / 1,000,000
```

Thinking tokens are charged at the output price.



## generic streaming response from gemini (we only take the "text" filed from here for example i sent hi in streaming it cam 'Hello! How can - i help - you)
Friday : sdk_http_response=HttpResponse(
  headers=<dict len=11>
) candidates=[Candidate(
  content=Content(
    parts=[
      Part(
        text='Hello! How can'
      ),
    ],
    role='model'
  ),
  index=0
)] create_time=None model_version='gemini-3.5-flash-lite' prompt_feedback=None response_id='Vskwa5LOF6m_4t4PsJG6wQc' usage_metadata=GenerateContentResponseUsageMetadata(
  candidates_token_count=4,
  prompt_token_count=15,
  prompt_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=15
    ),
  ],
  service_tier=<ServiceTier.STANDARD: 'standard'>,
  total_token_count=19
) model_status=None automatic_function_calling_history=None parsed=None
Friday : sdk_http_response=HttpResponse(
  headers=<dict len=11>
) candidates=[Candidate(
  content=Content(
    parts=[
      Part(
        text=' I help you today?'
      ),
    ],
    role='model'
  ),
  index=0
)] create_time=None model_version='gemini-3.5-flash-lite' prompt_feedback=None response_id='Vskwa5LOF6m_4t4PsJG6wQc' usage_metadata=GenerateContentResponseUsageMetadata(
  candidates_token_count=9,
  prompt_token_count=15,
  prompt_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=15
    ),
  ],
  service_tier=<ServiceTier.STANDARD: 'standard'>,
  total_token_count=24
) model_status=None automatic_function_calling_history=None parsed=None
Friday : sdk_http_response=HttpResponse(
  headers=<dict len=11>
) candidates=[Candidate(
  content=Content(
    parts=[
      Part(
        text='',
        thought_signature=b"\x12\xa4\x01\n\xa1\x01\x01X\xd5\x07{I\xf0\xc9\xbd\xc4\x91\xa1\xa0\x82\xcf\xbf\xa9\xf6\x01a\xc3y\xdae\xb0\xfc\xec\xc0\x19\xb7\xcdg\x8f\x02\x02\x94;\xa9\x1e\x8e}~\xee\x8e\xbd8G\x8a\x1a\xeb%N\x19&\xcc\xeb\xab?'R\xd8\xaf!\x03\x88\x16c\xdd\x17\x95\xc7G\xf6h\xa3\xb8\x81\x87\x94\xee\xe8p\x07\xed\xe0\x81\x04\x84\x9c\xc5k...'
      ),
    ],
    role='model'
  ),
  finish_reason=<FinishReason.STOP: 'STOP'>,
  index=0
)] create_time=None model_version='gemini-3.5-flash-lite' prompt_feedback=None response_id='Vskwa5LOF6m_4t4PsJG6wQc' usage_metadata=GenerateContentResponseUsageMetadata(
  candidates_token_count=9,
  prompt_token_count=15,
  prompt_tokens_details=[
    ModalityTokenCount(
      modality=<MediaModality.TEXT: 'TEXT'>,
      token_count=15
    ),
  ],
  service_tier=<ServiceTier.STANDARD: 'standard'>,
  total_token_count=24
) model_status=None automatic_function_calling_history=None parsed=None



also in few cases we get grounded_metadata for us to lookinto urls that the agent has accessed