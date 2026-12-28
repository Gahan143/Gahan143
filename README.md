## नमस्ते, I’m Gahan.

My team and I are building **NyayaLM**, a Nepali–English language model for Nepal’s laws. I work on the data, including a collection of articles about everyday questions like how to register a company or apply for a passport.

### Does a full stop count as Nepali?

<a href="https://huggingface.co/datasets/gahann/Nepali_law_articles_corpus">
  <picture>
    <source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/Gahan143/Gahan143/main/corpus-mobile.png">
    <img src="./corpus.png" alt="Language tags for 868 articles. The crawler tagged 815 as English and 53 as Nepali–English. The ring marks article 189." width="100%">
  </picture>
</a>

The circled dot is **article 189**, a business visa guide in English and Bengali. My crawler tagged it as Nepali–English. It found 82 characters in the Devanagari block, all copies of the same full stop, `।`. Bengali uses that mark too.

You can catch this one by looking for letters. Telling Nepali from Hindi is a harder problem.

[Run the Python check](https://github.com/Gahan143/Gahan143/blob/main/check_labels.py) · [Read the crawler](https://github.com/Gahan143/Nepali_law_articles_corpus) · [Explore the dataset](https://huggingface.co/datasets/gahann/Nepali_law_articles_corpus)

### Other work

I co-founded [WriteOnAI Labs](https://writeonai.com), [Eskycode](https://eskycode.com) and [TapToLink](https://taptolink.me). I’ve also worked on **ShikshaAI**, a chatbot that answers students’ questions using Nepal’s school textbooks for grades 8–12.

I built the website for [RB Engineering](https://gahan-rb.vercel.app), a workshop in Pokhara that builds and restores buses. I post my photography at [@gahanvisuals](https://www.instagram.com/gahanvisuals/).
