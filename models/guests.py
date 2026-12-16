# -*- coding: utf-8 -*-
from odoo import api, fields, models

class GuestsHotel(models.Model):
    _name = "hotel.guests"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _description = "Guests Hotel"

    name = fields.Char(string='Guest Name', tracking=True, required=True)
    ref = fields.Char(string='Reference', required=True)
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string='Gender',tracking=True)
    phone = fields.Char(string='Phone',tracking=True)
    age = fields.Integer(string='Age',tracking=True)

    active = fields.Boolean( string="Active", default=True)

    apartment_number = fields.Char(string='Apartment Number' , required=True , size=3)
    apartment_floor = fields.Selection( [('gf','Ground Floor'),('ff','First Floor'),('sf','Second Floor'),('tf','Third Floor')], string="Apartment Floor", required=True)
    apartment_degree = fields.Selection([('normal','Normal'),('five_stars','Five Stars'),('vip','VIP')], string='Apartment Degree', required=True)

    notes = fields.Text(string='Reception Notes')