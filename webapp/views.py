from django.shortcuts import render, get_object_or_404, redirect
from webapp.models import Category, Product
from webapp.forms import ProductForm, ProductSearchForm, CategoryForm

def products_view(request):
    form = ProductSearchForm(request.GET)
    products = Product.objects.filter(remainder__gt=0).order_by('category__name', 'name')

    if form.is_valid():
        search_query = form.cleaned_data.get('search')
        if search_query:
            products = products.filter(name__icontains=search_query)

    return render(request, 'products/index.html', {
        'products': products,
        'form': form
    })

def product_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/view.html', {'product': product})

def product_add_view(request):
    if request.method == 'GET':
        form = ProductForm()
        return render(request, 'products/add.html', {'form': form})
    elif request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            return redirect('product_view', pk=product.pk)
        return render(request, 'products/add.html', {'form': form})

def product_edit_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'GET':
        form = ProductForm(instance=product)
        return render(request, 'products/edit.html', {'product': product, 'form': form})
    elif request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            product = form.save()
            return redirect('product_view', pk=product.pk)
        return render(request, 'products/edit.html', {'product': product, 'form': form})

def product_delete_view(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect('products_view')

def category_products_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = category.products.filter(remainder__gt=0).order_by('name')
    return render(request, 'products/category_products.html', {
        'category': category,
        'products': products
    })

def categories_view(request):
    categories = Category.objects.all()
    return render(request, 'categories/index.html', {'categories': categories})

def category_add_view(request):
    if request.method == 'GET':
        form = CategoryForm()
        return render(request, 'categories/add.html', {'form': form})
    elif request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('categories_view')
        return render(request, 'categories/add.html', {'form': form})

def category_edit_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'GET':
        form = CategoryForm(instance=category)
        return render(request, 'categories/edit.html', {'category': category, 'form': form})
    elif request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect('categories_view')
        return render(request, 'categories/edit.html', {'category': category, 'form': form})

def category_delete_view(request, pk):
    category = get_object_or_404(Category, pk=pk)
    category.delete()
    return redirect('categories_view')