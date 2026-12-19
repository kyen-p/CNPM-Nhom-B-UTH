from odoo.tests.common import TransactionCase


class TestKnowledgeSmoke(TransactionCase):
    def test_01_security_groups_hierarchy(self):
        internal_user_group = self.env.ref("base.group_user")
        reader = self.env.ref("erp_knowledge_student.group_knowledge_reader")
        author = self.env.ref("erp_knowledge_student.group_knowledge_author")
        editor = self.env.ref("erp_knowledge_student.group_knowledge_editor")
        manager = self.env.ref("erp_knowledge_student.group_knowledge_manager")

        self.assertTrue(reader.id)
        self.assertIn(internal_user_group, reader.implied_ids)
        self.assertIn(reader, author.implied_ids)
        self.assertIn(author, editor.implied_ids)
        self.assertIn(editor, manager.implied_ids)

    def test_02_portal_user_has_no_knowledge_group(self):
        portal_group = self.env.ref("base.group_portal")
        portal_user = self.env["res.users"].create({
            "name": "Portal Knowledge Check User",
            "login": "portal_knowledge_check@example.com",
            "group_ids": [(6, 0, [portal_group.id])],
        })

        reader = self.env.ref("erp_knowledge_student.group_knowledge_reader")
        author = self.env.ref("erp_knowledge_student.group_knowledge_author")
        editor = self.env.ref("erp_knowledge_student.group_knowledge_editor")
        manager = self.env.ref("erp_knowledge_student.group_knowledge_manager")

        for grp in (reader, author, editor, manager):
            self.assertNotIn(portal_user, grp.user_ids)