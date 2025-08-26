from odoo import api, fields, models

class LibraryDashboard(models.TransientModel):
    _name = "library.dashboard"
    _description = "Tableau de bord SIGB (KPIs)"

    total_books = fields.Integer(compute="_compute_kpis", string="Livres")
    total_copies = fields.Integer(compute="_compute_kpis", string="Exemplaires")
    available_copies = fields.Integer(compute="_compute_kpis", string="Disponibles")
    active_loans = fields.Integer(compute="_compute_kpis", string="Emprunts en cours")
    overdue_loans = fields.Integer(compute="_compute_kpis", string="Emprunts en retard")
    active_members = fields.Integer(compute="_compute_kpis", string="Adhérents actifs")
    on_time_rate = fields.Float(compute="_compute_kpis", string="Taux de retour à l'heure (%)", digits=(16, 2))

    @api.depends()
    def _compute_kpis(self):
        Book = self.env["library.book"]
        Copy = self.env["library.copy"]
        Loan = self.env["library.loan"]
        Member = self.env["library.member"]

        total_books = Book.search_count([])
        total_copies = Copy.search_count([])
        available_copies = Copy.search_count([("state", "=", "available")])
        active_loans = Loan.search_count([("date_returned", "=", False)])
        overdue_loans = Loan.search_count([("state", "=", "late")])
        active_members = Member.search_count([("active", "=", True)])

        total_closed = Loan.search_count([("state", "=", "returned")])
        on_time = total_closed
        rate = (on_time / total_closed) * 100.0 if total_closed else 0.0

        for rec in self:
            rec.total_books = total_books
            rec.total_copies = total_copies
            rec.available_copies = available_copies
            rec.active_loans = active_loans
            rec.overdue_loans = overdue_loans
            rec.active_members = active_members
            rec.on_time_rate = rate
