{
  "name": "SIGB Dashboard",
  "summary": "Système Intégré de Gestion de Bibliothèque (Livres, Exemplaires, Adhérents, Emprunts) + Dashboard simple",
  "version": "16.0.1.0.0",
  "license": "LGPL-3",
  "author": "You",
  "depends": ["base", "web"],
  "data": [
    "security/ir.model.access.csv",
    "views/book_views.xml",
    "views/member_views.xml",
    "views/loan_views.xml",
    "views/dashboard_views.xml",
    "views/menuitems.xml"
  ],
  "installable": true,
  "application": true
}
