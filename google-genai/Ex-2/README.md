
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
