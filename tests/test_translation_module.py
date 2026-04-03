import unittest


class TestTranslationModule(unittest.TestCase):
    def test_clean_translation_output_picks_first_non_empty_line(self):
        # 允许模型返回多行/前后空白，主链路只取第一条有效翻译文本
        from translation import clean_translation_output

        content = "\n  \n第一行翻译\n第二行可能是多余内容"
        self.assertEqual(clean_translation_output(content), "第一行翻译")

    def test_build_prompt_contains_target_and_source_text(self):
        from translation import build_prompt

        prompt = build_prompt(text="你好", target_language="English")
        self.assertIn("把下面的文本翻译成English", prompt)
        self.assertIn("你好", prompt)
        self.assertIn("不要额外解释", prompt)

    def test_translate_text_retries_on_empty_output(self):
        from translation import translate_text

        attempts = {"n": 0}

        def fake_request(_prompt: str) -> str:
            attempts["n"] += 1
            # 前两次返回空，第三次才返回包含多行的结果
            if attempts["n"] < 3:
                return ""
            return "正确翻译\n不需要的解释"

        result = translate_text(
            text="你今天怎么样？",
            target_language="English",
            max_retries=3,
            request_func=fake_request,
            sleep_func=lambda _seconds: None,
        )

        self.assertEqual(result, "正确翻译")
        self.assertEqual(attempts["n"], 3)

    def test_validate_rejects_empty_text_and_target(self):
        from translation import validate_inputs

        with self.assertRaises(ValueError):
            validate_inputs(text="   ", target_language="English")

        with self.assertRaises(ValueError):
            validate_inputs(text="你好", target_language="  ")


if __name__ == "__main__":
    unittest.main()

