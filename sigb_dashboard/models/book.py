from odoo import fields, models

class LibraryBook(models.Model):
    _name = "library.book"
    _description = "Livre"

    name = fields.Char("Titre", required=True)
    author = fields.Char("Auteur")
    isbn = fields.Char("ISBN")
    category = fields.Char("Catégorie")
    copy_ids = fields.One2many("library.copy", "book_id", string="Exemplaires")


class LibraryCopy(models.Model):
    _name = "library.copy"
    _description = "Exemplaire de livre"

    name = fields.Char("Code exemplaire", required=True)
    book_id = fields.Many2one("library.book", string="Livre", required=True, ondelete="cascade")
    state = fields.Selection([
        ("available", "Disponible"),
        ("borrowed", "Emprunté"),
        ("lost", "Perdu"),
    ], default="available", string="Statut")
