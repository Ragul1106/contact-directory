from flask import Blueprint, render_template, redirect, url_for, flash, request
from models import db, Contact
from forms import ContactForm

main = Blueprint('main', __name__)

@main.route('/')
def index():
    contacts = Contact.query.order_by(Contact.name.asc()).all()
    return render_template('index.html', contacts=contacts)

@main.route('/add', methods=['GET', 'POST'])
def add_contact():
    form = ContactForm()
    if form.validate_on_submit():
        contact = Contact(
            name=form.name.data,
            phone=form.phone.data,
            email=form.email.data,
            address=form.address.data
        )
        db.session.add(contact)
        db.session.commit()
        flash('Contact added successfully!', 'success')
        return redirect(url_for('main.index'))
    return render_template('add_contact.html', form=form)

@main.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_contact(id):
    contact = Contact.query.get_or_404(id)
    form = ContactForm(obj=contact)
    if form.validate_on_submit():
        contact.name = form.name.data
        contact.phone = form.phone.data
        contact.email = form.email.data
        contact.address = form.address.data
        db.session.commit()
        flash('Contact updated successfully!', 'info')
        return redirect(url_for('main.index'))
    return render_template('edit_contact.html', form=form, contact=contact)

@main.route('/delete/<int:id>')
def delete_contact(id):
    contact = Contact.query.get_or_404(id)
    db.session.delete(contact)
    db.session.commit()
    flash('Contact deleted successfully!', 'danger')
    return redirect(url_for('main.index'))

def init_routes(app):
    app.register_blueprint(main)
