from pathlib import Path
import plistlib
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "Play Song (Alfred 5).alfredworkflow"
NEW_COMMANDS = ("repeat1", "repeatall", "repeatnone", "suggestless", "suggestmore")


class Alfred5PackageTest(unittest.TestCase):
    def setUp(self):
        with ZipFile(PACKAGE) as package:
            self.names = set(package.namelist())
            self.workflow = plistlib.loads(package.read("info.plist"))
            self.scripts = {
                name: package.read(name).decode()
                for name in self.names
                if name.startswith("actions/") and name.endswith(".applescript")
            }

    def test_requested_controls_are_packaged(self):
        objects = self.workflow["objects"]
        by_uid = {obj["uid"]: obj for obj in objects}
        connections = self.workflow["connections"]
        keywords = {
            obj["config"]["keyword"]: obj
            for obj in objects
            if obj["type"] == "alfred.workflow.input.keyword"
        }

        self.assertTrue(set(NEW_COMMANDS).issubset(keywords))
        self.assertNotIn("mrepeat", keywords)
        self.assertNotIn("mshuffle", keywords)
        self.assertTrue({"shuffleon", "shuffleoff", "shuffletoggle"}.issubset(keywords))
        self.assertNotIn("actions/mshuffle.applescript", self.names)

        def destinations(uid):
            return [edge["destinationuid"] for edge in connections.get(uid, [])]

        expected_fragments = {
            "repeat1": ["set song repeat to one"],
            "repeatall": ["set song repeat to all"],
            "repeatnone": ["set song repeat to off"],
            "suggestless": ["favorited", "disliked"],
            "suggestmore": ["favorited", "disliked"],
        }
        for command in NEW_COMMANDS:
            keyword_obj = keywords[command]
            action_uids = [
                uid
                for uid in destinations(keyword_obj["uid"])
                if by_uid[uid]["type"] == "alfred.workflow.action.script"
            ]
            self.assertEqual(len(action_uids), 1, command)
            action_uid = action_uids[0]
            external = [
                obj
                for obj in objects
                if obj["type"] == "alfred.workflow.trigger.external"
                and obj["config"]["triggerid"] == command
            ]
            self.assertEqual(len(external), 1, command)
            self.assertIn(action_uid, destinations(external[0]["uid"]))

            script_name = f"actions/{command}.applescript"
            self.assertIn(script_name, self.names)
            self.assertIn(script_name, by_uid[action_uid]["config"]["script"])
            for fragment in expected_fragments[command] + ["artist of", "name of", "display notification"]:
                self.assertIn(fragment, self.scripts[script_name], command)
            if command.startswith("repeat"):
                script = self.scripts[script_name]
                self.assertIn("No current track", script, command)
                self.assertIn("could not confirm", script, command)
                self.assertLess(script.index("set song repeat"), script.index("current track"), command)


if __name__ == "__main__":
    unittest.main()
