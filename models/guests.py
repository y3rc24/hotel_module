# -*- coding: utf-8 -*-
from odoo import api, fields, models

class GuestsHotel(models.Model):
    _name = "hotel.guests"
    _description = "Guests Hotel"

    name = fields.Char(string='Guest Name', required=True)
    ref = fields.Char(string='Reference', required=True)
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string='Gender')
    phone = fields.Char(string='Phone')
    age = fields.Integer(string='Age')

    apartment_number = fields.Char(string='Apartment Number' , required=True , size=3)
    apartment_floor = fields.Selection( [('gf','Ground Floor'),('ff','First Floor'),('sf','Second Floor'),('tf','Third Floor')], string="Apartment Floor", required=True)
    apartment_degree = fields.Selection([('normal','Normal'),('five_stars','Five Stars'),('vip','VIP')], string='Apartment Degree', required=True)

    notes = fields.Text(string='Reception Notes')