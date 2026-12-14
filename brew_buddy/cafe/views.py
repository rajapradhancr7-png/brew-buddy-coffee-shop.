from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Q
from .forms import MenuItemForm
from .models import MenuItem

def home(request):
    featured_items = MenuItem.objects.filter(is_available=True)[:3]
    return render(request, "cafe/home.html", {"featured_items": featured_items})

def menu(request):
    query = request.GET.get("q", "").strip()
    items = MenuItem.objects.filter(is_available=True)
    if query:
        items = items.filter(Q(name__icontains=query) | Q(description__icontains=query) | Q(category__icontains=query))
    return render(request, "cafe/menu.html", {"items": items, "query": query})

@login_required
def manage_menu(request):
    items = MenuItem.objects.all()
    return render(request, "cafe/manage_menu.html", {"items": items})

@login_required
def add_menu_item(request):
    form = MenuItemForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Menu item added successfully.")
        return redirect("cafe:manage_menu")
    return render(request, "cafe/menu_form.html", {"form": form, "page_title": "Add menu item"})

@login_required
def edit_menu_item(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    form = MenuItemForm(request.POST or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Menu item updated successfully.")
        return redirect("cafe:manage_menu")
    return render(request, "cafe/menu_form.html", {"form": form, "page_title": "Edit menu item"})

@login_required
def delete_menu_item(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Menu item deleted.")
        return redirect("cafe:manage_menu")
    return render(request, "cafe/confirm_delete.html", {"item": item})
