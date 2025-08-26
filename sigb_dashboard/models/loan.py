from odoo import api, fields, models, _

class LibraryLoan(models.Model):
    _name = "library.loan"
    _description = "Emprunt"
    _order = "date_borrowed desc"

    name = fields.Char("Référence", default=lambda self: _("Emprunt"))
    member_id = fields.Many2one("library.member", string="Adhérent", required=True)
    copy_id = fields.Many2one("library.copy", string="Exemplaire", required=True)
    book_id = fields.Many2one(related="copy_id.book_id", store=True, string="Livre")

    date_borrowed = fields.Date("Date d'emprunt", default=fields.Date.today, required=True)
    due_date = fields.Date("Date de retour prévue", required=True)
    date_returned = fields.Date("Date de retour effective")

    state = fields.Selection(
        [("borrowed", "En cours"), ("returned", "Retourné"), ("late", "En retard")],
        compute="_compute_state", store=True, string="Statut",
    )

    _sql_constraints = [
        ("copy_unique_active_loan",
         "unique(copy_id, date_returned)",
         "Cet exemplaire a déjà un emprunt actif (non retourné)."),
    ]

    @api.depends("due_date", "date_returned")
    def _compute_state(self):
        today = fields.Date.context_today(self)
        for rec in self:
            if rec.date_returned:
                rec.state = "returned"
            else:
                rec.state = "late" if rec.due_date and rec.due_date < today else "borrowed"

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for rec in records:
            if rec.copy_id:
                rec.copy_id.state = "borrowed"
        return records

    def write(self, vals):
        res = super().write(vals)
        for rec in self:
            if rec.date_returned:
                rec.copy_id.state = "available"
        return res
