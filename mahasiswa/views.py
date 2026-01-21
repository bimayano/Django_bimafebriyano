from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Count
import json
from django.contrib.auth.decorators import login_required
from .forms import MahasiswaForm, DosenForm, MataKuliahForm
from .models import Mahasiswa, Dosen, MataKuliah

# ===================== MAHASISWA =====================
@login_required(login_url='/login/')
def input_mahasiswa(request):
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            form.save()
            pesan = "Data mahasiswa berhasil disimpan"
            form = MahasiswaForm()
    else:
        form = MahasiswaForm()

    data = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/input.html', {
        'form': form,
        'pesan': pesan,
        'data': data
    })


@login_required(login_url='/login/')
def edit_mahasiswa(request, pk):
    obj = get_object_or_404(Mahasiswa, pk=pk)
    form = MahasiswaForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('mahasiswa:input_mahasiswa')
    return render(request, 'mahasiswa/edit.html', {'form': form})


@login_required(login_url='/login/')
def delete_mahasiswa(request, pk):
    obj = get_object_or_404(Mahasiswa, pk=pk)
    obj.delete()
    return redirect('mahasiswa:input_mahasiswa')


# ===================== DOSEN =====================
@login_required(login_url='/login/')
def input_dosen(request):
    pesan = ""
    if request.method == 'POST':
        form = DosenForm(request.POST)
        if form.is_valid():
            form.save()
            pesan = "Data dosen berhasil disimpan"
            form = DosenForm()
    else:
        form = DosenForm()

    data = Dosen.objects.all()
    return render(request, 'mahasiswa/input_dosen.html', {
        'form': form,
        'pesan': pesan,
        'data_dosen': data
    })


@login_required(login_url='/login/')
def edit_dosen(request, pk):
    obj = get_object_or_404(Dosen, pk=pk)
    form = DosenForm(request.POST or None, instance=obj)
    if form.is_valid():
        form.save()
        return redirect('mahasiswa:input_dosen')
    return render(request, 'mahasiswa/edit.html', {'form': form})


@login_required(login_url='/login/')
def delete_dosen(request, pk):
    obj = get_object_or_404(Dosen, pk=pk)
    obj.delete()
    return redirect('mahasiswa:input_dosen')


# ===================== MATA KULIAH =====================
@login_required(login_url='/login/')
def input_matakuliah(request):
    pesan = ""
    if request.method == 'POST':
        form = MataKuliahForm(request.POST)
        if form.is_valid():
            form.save()
            pesan = "Data mata kuliah berhasil disimpan"
            form = MataKuliahForm()
    else:
        form = MataKuliahForm()

    semua_matakuliah = MataKuliah.objects.all()
    return render(request, 'mahasiswa/input_matakuliah.html', {
        'form': form,
        'pesan': pesan,
        'semua_matakuliah': semua_matakuliah
    })


@login_required(login_url='/login/')
def edit_matakuliah(request, pk):
    matakuliah = get_object_or_404(MataKuliah, pk=pk)
    form = MataKuliahForm(request.POST or None, instance=matakuliah)
    if form.is_valid():
        form.save()
        return redirect('mahasiswa:input_matakuliah')
    return render(request, 'mahasiswa/edit.html', {'form': form})


@login_required(login_url='/login/')
def delete_matakuliah(request, pk):
    get_object_or_404(MataKuliah, pk=pk).delete()
    return redirect('mahasiswa:input_matakuliah')

def statistik(request):
    # Aggregate number of mata kuliah per mahasiswa (by id to keep it unique)
    # order students by name (alphabetical) to avoid a monotonically-decreasing visual
    qs_students = MataKuliah.objects.values('mhs_mk', 'mhs_mk__nama').annotate(count=Count('id')).order_by('mhs_mk__nama')
    student_labels = [item['mhs_mk__nama'] or 'Unknown' for item in qs_students]
    student_counts = [item['count'] for item in qs_students]

    # Build per-student details: list of "Course (Dosen)"
    student_details = []
    for item in qs_students:
        cursos = MataKuliah.objects.filter(mhs_mk__id=item['mhs_mk']).values_list('nama_mk', 'dosen_mk__nama')
        student_details.append([f"{c[0]} ({c[1] or 'Unknown'})" for c in cursos])

    # Aggregate number of mata kuliah per dosen (by id)
    # order dosen by name (alphabetical)
    qs_dosen = MataKuliah.objects.values('dosen_mk', 'dosen_mk__nama').annotate(count=Count('id')).order_by('dosen_mk__nama')
    dosen_labels = [item['dosen_mk__nama'] or 'Unknown' for item in qs_dosen]
    dosen_counts = [item['count'] for item in qs_dosen]

    # Build per-dosen details: list of "Course (Mahasiswa)"
    dosen_details = []
    for item in qs_dosen:
        cursos = MataKuliah.objects.filter(dosen_mk__id=item['dosen_mk']).values_list('nama_mk', 'mhs_mk__nama')
        dosen_details.append([f"{c[0]} ({c[1] or 'Unknown'})" for c in cursos])

    context = {
        'student_labels': json.dumps(student_labels),
        'student_counts': json.dumps(student_counts),
        'dosen_labels': json.dumps(dosen_labels),
        'dosen_counts': json.dumps(dosen_counts),
        'student_details': json.dumps(student_details),
        'dosen_details': json.dumps(dosen_details),
    }
    return render(request, 'mahasiswa/statistics.html', context)


@login_required(login_url='/login/')
def rekap_pengambilan(request):
    # Build per-student course list with selected dosen
    students = Mahasiswa.objects.all().order_by('nama')
    rekap = []
    for s in students:
        mks = MataKuliah.objects.filter(mhs_mk=s).select_related('dosen_mk')
        rekap.append({
            'mahasiswa': s,
            'mata_kuliah': mks
        })

    return render(request, 'mahasiswa/rekap.html', {'rekap': rekap})


def index(request):
    return render(request, 'index.html')

