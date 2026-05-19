from odoo import models, fields

class Task(models.Model):
    _name = 'task.task'
    _description = 'Task'

    name = fields.Char(string="Nom", required=True)
    state = fields.Selection([
        ('new', 'Nouveau'),
        ('progress', 'En cours'),
        ('done', 'Terminé')
    ], default='new')