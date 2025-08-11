from django.shortcuts import render, redirect, get_object_or_404
from .models import Expense
from .forms import ExpenseForm
from django.db.models import Sum, Count
from django.utils import timezone
import json
from datetime import date, datetime
from django.urls import reverse

def expense_list(request):
    """
    Displays a list of all expenses, a dashboard, and a category chart,
    filterable by month and year.
    """
    try:
        # Get selected year and month from the request, defaulting to the current ones
        year = int(request.GET.get('year', timezone.now().year))
        month = int(request.GET.get('month', timezone.now().month))
        # Basic validation to ensure month is within a valid range
        if not 1 <= month <= 12:
            month = timezone.now().month
        month_name = datetime(year, month, 1).strftime('%B')
    except (ValueError, TypeError):
        # Default to current month and year if URL parameters are invalid
        year = timezone.now().year
        month = timezone.now().month
        month_name = datetime(year, month, 1).strftime('%B')

    # Filter expenses by selected month and year
    expenses = Expense.objects.filter(date__year=year, date__month=month)
    
    # Aggregate total expenses and count in a single query for better performance
    expense_summary = expenses.aggregate(
        total_amount=Sum('amount'),
        total_count=Count('id')
    )
    total_expenses = expense_summary['total_amount'] or 0
    expense_count = expense_summary['total_count'] or 0

    # Calculate data for the chart based on the filtered expenses
    category_summary = (
        expenses
        .values('category')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )
    
    category_labels = [item['category'] for item in category_summary]
    category_data = [float(item['total']) for item in category_summary]

    # Create lists of years and months for the dropdowns
    years = range(2020, timezone.now().year + 2)
    # The year in the datetime object doesn't matter for fetching month names
    months = [(m, datetime(1900, m, 1).strftime('%B')) for m in range(1, 13)]

    context = {
        'expenses': expenses,
        'total_expenses': total_expenses,
        'expense_count': expense_count, # Pass the more efficient count to the template
        'category_labels': json.dumps(category_labels),
        'category_data': json.dumps(category_data),
        'years': years,
        'months': months,
        'selected_year': year,
        'selected_month': month,
        'month_name': month_name
    }
    return render(request, 'tracker/index.html', context)


def add_expense(request):
    """
    Handles the creation of a new expense.
    The date field now intelligently defaults to the month being viewed, or today's date.
    """
    initial_data = {'date': timezone.now().date()}
    
    # Check if a specific month/year is being viewed from the URL parameters
    try:
        year = int(request.GET.get('year'))
        month = int(request.GET.get('month'))
        if 1 <= month <= 12:
            # Set the initial date to the first of the viewed month.
            # This helps the user add an expense to the month they are looking at.
            initial_data['date'] = date(year, month, 1)
    except (ValueError, TypeError, AttributeError):
        # If params are missing or invalid, we'll use the default (today's date)
        pass

    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            new_expense = form.save()
            # Redirect to the page showing the month/year of the new expense
            redirect_url = f"{reverse('expense_list')}?year={new_expense.date.year}&month={new_expense.date.month}"
            return redirect(redirect_url)
    else:
        # Initialize the form with our determined default date
        form = ExpenseForm(initial=initial_data)
        
    return render(request, 'tracker/add.html', {'form': form})

def edit_expense(request, id):
    """
    Handles editing an existing expense and redirects to the
    month of the updated expense. (No changes needed here)
    """
    expense = get_object_or_404(Expense, id=id)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            updated_expense = form.save()
            # Redirect to the page showing the month/year of the updated expense
            redirect_url = f"{reverse('expense_list')}?year={updated_expense.date.year}&month={updated_expense.date.month}"
            return redirect(redirect_url)
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'tracker/edit_expense.html', {'form': form})

def delete_expense(request, id):
    """
    Shows a confirmation page before deleting an expense and redirects
    to the month of the deleted expense. (No changes needed here)
    """
    expense = get_object_or_404(Expense, id=id)
    expense_date = expense.date
    if request.method == 'POST':
        expense.delete()
        # Redirect to the page showing the month/year of the deleted expense
        redirect_url = f"{reverse('expense_list')}?year={expense_date.year}&month={expense_date.month}"
        return redirect(redirect_url)
    return render(request, 'tracker/delete_confirm.html', {'expense': expense})
