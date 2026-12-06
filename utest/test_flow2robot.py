import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from MaestroLibrary.flow2robot import convert, escape, to_locator

FLOW = """\
appId: com.example.app
---
- launchApp:
    clearState: true
- tapOn:
    id: "email"
- inputText: "user@example.com"
- tapOn: "Sign in (2)"
- tapOn:
    text: "Next"
    index: 1
- assertVisible: "Welc.*"
- scrollUntilVisible:
    element:
      id: footer
    direction: UP
    timeout: 5000
- back
- stopApp
"""


class Flow2RobotTest(unittest.TestCase):
    def test_convert(self):
        self.assertEqual(convert(FLOW, "Login").splitlines()[4:], [
            "Login",
            "    Open Application    com.example.app    clear_state=True",
            "    Input Text    id\\=email    user@example.com",
            "    Click Element    regex\\=Sign in (2)",
            "    Run Flow    - {tapOn: {text: Next, index: 1}}",
            "    Wait Until Page Contains Element    regex\\=Welc.*",
            "    Scroll Up    id\\=footer    timeout=5s",
            "    Go Back",
            "    Terminate Application    com.example.app",
        ])

    def test_locators(self):
        self.assertEqual(to_locator("Network & internet"), "text=Network & internet")
        self.assertEqual(to_locator({"id": "a.b", "label": "x"}), "id_regex=a.b")
        self.assertEqual(to_locator({"point": "50%,50%"}), "point=50%,50%")
        self.assertIsNone(to_locator({"text": "OK", "index": 0}))

    def test_edge_commands(self):
        steps = convert("- takeScreenshot: home\n- runFlow: sub/login.yaml\n- {tapOn: A, back: null}\n")
        self.assertEqual(steps.splitlines()[5:], [
            "    Capture Page Screenshot    home.jpg",
            "    Run Flow    ${CURDIR}/sub/login.yaml",
            "    Run Flow    - {tapOn: A, back: null}",
        ])

    def test_inside_swipe_random_and_paste(self):
        flow = """\
- tapOn: {id: slider, point: '90%, 50%'}
- swipe: {from: {id: pager, point: '50%,80%'}, direction: up, duration: 400}
- swipe: {from: {text: Card}, direction: LEFT}
- inputRandomEmail
- inputRandomNumber: {length: 6}
- inputRandomEmail: {length: 3}
- setClipboard: abc
- pasteText
- setClipboard: lone
"""
        self.assertEqual(convert(flow).splitlines()[5:], [
            "    Tap Element At    id\\=slider    90%,50%",
            "    Swipe From Element    id\\=pager    UP    point=50%,80%    duration=0.4s",
            "    Swipe From Element    text\\=Card    LEFT",
            "    Input Random    Email",
            "    Input Random    Number    length=6",
            "    Run Flow    - {inputRandomEmail: {length: 3}}",
            "    Paste Text    abc",
            "    Run Flow    - {setClipboard: lone}",
        ])

    def test_escape(self):
        self.assertEqual(escape(""), "${EMPTY}")
        self.assertEqual(escape("a   b "), "a \\ \\ b\\ ")
        self.assertEqual(escape("#tag"), "\\#tag")
        self.assertEqual(escape("c:\\x"), "c:\\\\x")


if __name__ == "__main__":
    unittest.main()
