# How an LLM writes an answer

Files for AI Concepts for Testers 1: **AI Made Up a Delivery Date. Here's How**

| File | Use it to |
|---|---|
| [ai-feature-test-worksheet.xlsx](ai-feature-test-worksheet.xlsx) | Mark every fact in an answer as given, learned or guessed, answer five questions about any AI feature, log ten runs of each test, and work out how many runs you need. Includes a quiz. |
| [next_word.py](next_word.py) | Watch an answer being written, one word at a time |
| [test_order_bot.py](test_order_bot.py) | Run the video's three tests, ten times each, on two pretend chatbots |
| [messages.txt](messages.txt) | Sample sentences for `next_word.py` to learn from |

```
python next_word.py
python next_word.py --runs 1000
python next_word.py --learn messages.txt --runs 1000
python test_order_bot.py
```

Keep the files in one folder. The "Guessing bot" is meant to fail all three tests.

**Exercise:** add ten more "on Friday" lines to `messages.txt` and run it again. What does the model say most often now, and is it any more true?
