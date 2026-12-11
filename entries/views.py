from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Entry, Category
from django.urls import reverse_lazy
from .forms import RegisterForm, EntryForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db.models import Q
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.utils import timezone


class DashboardView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = 'entries/dashboard.html'
    context_object_name = 'entries'
    ordering = ['-date_creation']
    paginate_by = 4

    def get_queryset(self):
        queryset = super().get_queryset()

        search = self.request.GET.get('search')
        category = self.request.GET.get('category')

        if search:
            queryset = queryset.filter(
                Q(titre__icontains=search) |
                Q(contenu__icontains=search) |
                Q(auteur__username__icontains=search) |
                Q(categorie__nom__icontains=search) |
                Q(id__icontains=search)
            )

        if category and category != "all":
            queryset = queryset.filter(categorie__id=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.all()
        return context


class CategorieListView(LoginRequiredMixin, ListView):
    model = Category
    template_name = 'entries/list_categorie.html'
    context_object_name = 'categories'


class EntryListView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = 'entries/liste.html'
    context_object_name = 'entries'
    ordering = ['-date_creation']
    paginate_by = 3
    


class EntryDetailView(LoginRequiredMixin, DetailView):
    model = Entry
    template_name = 'entries/detail.html'
    context_object_name = 'entry'


class RegisterView(CreateView):
    form_class = RegisterForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')


class EntryCreateView(LoginRequiredMixin, CreateView):
    model = Entry
    form_class = EntryForm
    template_name = 'entries/create.html'
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        form.instance.auteur = self.request.user
        return super().form_valid(form)
    


class EntryUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Entry
    form_class = EntryForm
    template_name = 'entries/update.html'
    success_url = reverse_lazy('dashboard')

    def test_func(self):
        entry = self.get_object()
        return self.request.user == entry.auteur
    

class EntryDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Entry
    template_name = 'entries/delete.html'
    success_url = reverse_lazy('dashboard')

    def test_func(self):
        entry = self.get_object()
        return self.request.user == entry.auteur


@login_required
def export_logs(request):

    entries = Entry.objects.all().select_related(
    'categorie', 'auteur'
    ).order_by('-date_creation')

    # Création du fichier Excel
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Historique des activités"

    # En-têtes du tableau
    sheet.append([
        'ID',
        'Titre',
        'Catégorie',
        'Description',
        'Auteur',
        'Date de création'
    ])

    # Ajout des activités
    for entry in entries:
        sheet.append([
            entry.id,
            entry.titre,
            entry.categorie.nom,
            entry.contenu,
            entry.auteur.get_full_name() or entry.auteur.username,
            timezone.localtime(entry.date_creation).replace(tzinfo=None)
        ])

        # Protection contre l'injection de formules
        for cell in sheet[sheet.max_row][1:5]:
            cell.data_type = 's'

    # Style des en-têtes
    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            fill_type="solid",
            fgColor="0D6EFD"
        )
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

    sheet.row_dimensions[1].height = 30

    # Largeur des colonnes
    sheet.column_dimensions['A'].width = 8
    sheet.column_dimensions['B'].width = 35
    sheet.column_dimensions['C'].width = 25
    sheet.column_dimensions['D'].width = 60
    sheet.column_dimensions['E'].width = 25
    sheet.column_dimensions['F'].width = 25

    # Bordures
    border = Border(
        bottom=Side(style="thin", color="DEE2E6")
    )

    # Mise en forme des lignes
    for row in sheet.iter_rows(min_row=2):

        for cell in row:
            cell.alignment = Alignment(
                vertical="center",
                wrap_text=True
            )

            cell.border = border

            if cell.row % 2 == 0:
                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="EEF4FF"
                )

        # Centrer les identifiants
        row[0].alignment = Alignment(
            horizontal="center",
            vertical="center"
        )

        # Format des dates
        row[5].number_format = "dd/mm/yyyy hh:mm"

    # Activation des filtres
    sheet.auto_filter.ref = sheet.dimensions

    # Figer la première ligne
    sheet.freeze_panes = "A2"

    # Téléchargement du fichier Excel
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    response['Content-Disposition'] = (
        'attachment; filename="historique_activites.xlsx"'
    )

    workbook.save(response)

    return response