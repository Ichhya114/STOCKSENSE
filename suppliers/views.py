
from django.shortcuts import render, redirect, get_object_or_404
from .models import Supplier


def supplier_list(request):
    if request.method == 'POST':
        supplier_name = request.POST.get('supplier_name')
        contact_person = request.POST.get('contact_person')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        address = request.POST.get('address')
        description = request.POST.get('description')

        if supplier_name and phone:
            Supplier.objects.create(
                supplier_name=supplier_name,
                contact_person=contact_person,
                phone=phone,
                email=email,
                address=address,
                description=description
            )

        return redirect('supplier_list')

    suppliers = Supplier.objects.all()

    return render(request, 'supplier_list.html', {
        'suppliers': suppliers
    })


def delete_supplier(request, supplier_id):
    supplier = get_object_or_404(Supplier, id=supplier_id)

    if request.method == 'POST':
        supplier.delete()
        return redirect('supplier_list')

    return redirect('supplier_list')
