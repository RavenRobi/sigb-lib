from odoo import fields, models

class LibraryMember(models.Model):
    _name = "library.member"
    _description = "Adhérent"
    _order = "name"

    name = fields.Char("Nom", required=True)
    email = fields.Char("Email")
    phone = fields.Char("Téléphone")
    active = fields.Boolean(default=True)
    date_joined = fields.Date("Date d'adhésion", default=fields.Date.today)
    loan_ids = fields.One2many("library.loan", "member_id", string="Emprunts")
