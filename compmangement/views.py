from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import Lab, ComputerUnit, CustomUser
import json
import csv
import io
import re
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from datetime import datetime


# Authentication Views
@csrf_exempt
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if not email or not password:
            return JsonResponse({'success': False, 'message': 'Email and password are required'}, status=400)
        
        try:
            user = CustomUser.objects.get(email=email)
            if user.check_password(password):
                login(request, user)
                return JsonResponse({'success': True, 'message': 'Login successful!', 'redirect': '/dashboard/'})
            else:
                return JsonResponse({'success': False, 'message': 'Invalid credentials'}, status=401)
        except CustomUser.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Invalid credentials'}, status=401)
    
    return render(request, 'login_signup.html')


@csrf_exempt
def signup_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        full_name = request.POST.get('name')
        password = request.POST.get('password')
        
        if not email or not full_name or not password:
            return JsonResponse({'success': False, 'message': 'All fields are required'}, status=400)
        
        # Password validation
        has_upper = bool(re.search(r'[A-Z]', password))
        has_number = bool(re.search(r'[0-9]', password))
        has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
        
        if not (has_upper and has_number and has_special):
            return JsonResponse({'success': False, 'message': 'Password must contain uppercase, number, and special character'}, status=400)
        
        # Check if user already exists
        if CustomUser.objects.filter(email=email).exists():
            return JsonResponse({'success': False, 'message': 'Email already registered'}, status=400)
        
        try:
            user = CustomUser.objects.create_user(email=email, full_name=full_name, password=password)
            return JsonResponse({'success': True, 'message': 'Account created successfully!'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': f'Error creating account: {str(e)}'}, status=400)
    
    return render(request, 'login_signup.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'Logged out successfully')
    return redirect('/login_signup/')


def forgot_password_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = CustomUser.objects.get(email=email)
            # In production, send password reset email here
            messages.success(request, f'Password reset link sent to {email}')
        except CustomUser.DoesNotExist:
            messages.error(request, 'Email not found')
    return render(request, 'forgot_password.html')


# Page Views
@login_required
def dashboard(request):
    labs = Lab.objects.all()
    return render(request, 'dashboard.html', {'labs': labs})


@login_required
def create_lab_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            lab = Lab.objects.create(
                lab_name=data.get('labName'),
                num_computers=data.get('numComputers', 0),
                num_monitors=data.get('numMonitors', 0),
                num_mouse=data.get('numMouse', 0),
                num_keyboards=data.get('numKeyboards', 0),
                num_chairs=data.get('numChairs', 0),
                num_cables=data.get('numCables', 0),
                num_cpu=data.get('numCpu', 0),
                issues_in_lab=data.get('issuesInLab', ''),
                future_requirements=data.get('futureRequirements', ''),
                immediate_requirements=data.get('immediateRequirements', ''),
                created_by=request.user
            )
            
            # Create computer units
            detailed_inventory = data.get('detailedInventory', [])
            for unit_data in detailed_inventory:
                ComputerUnit.objects.create(
                    lab=lab,
                    unit_number=unit_data.get('unit'),
                    assigned_to=unit_data.get('assignedTo', 'Unassigned'),
                    is_working=unit_data.get('isWorking', True),
                    issue_description=unit_data.get('issue')
                )
            
            return JsonResponse({'success': True, 'message': 'Lab created successfully', 'lab_id': lab.id})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    
    return render(request, 'create_lab.html')


@login_required
def edit_lab_view(request):
    lab_id = request.GET.get('labId')
    if not lab_id:
        return render(request, 'edit_lab.html', {'lab': None})
    
    lab = get_object_or_404(Lab, id=lab_id)
    
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            lab.lab_name = data.get('labName', lab.lab_name)
            lab.num_computers = data.get('numComputers', lab.num_computers)
            lab.num_monitors = data.get('numMonitors', lab.num_monitors)
            lab.num_mouse = data.get('numMouse', lab.num_mouse)
            lab.num_keyboards = data.get('numKeyboards', lab.num_keyboards)
            lab.num_chairs = data.get('numChairs', lab.num_chairs)
            lab.num_cables = data.get('numCables', lab.num_cables)
            lab.num_cpu = data.get('numCpu', lab.num_cpu)
            lab.issues_in_lab = data.get('issuesInLab', lab.issues_in_lab)
            lab.future_requirements = data.get('futureRequirements', lab.future_requirements)
            lab.immediate_requirements = data.get('immediateRequirements', lab.immediate_requirements)
            lab.save()
            
            # Update computer units
            lab.computer_units.all().delete()  # Delete old units
            detailed_inventory = data.get('detailedInventory', [])
            for unit_data in detailed_inventory:
                ComputerUnit.objects.create(
                    lab=lab,
                    unit_number=unit_data.get('unit'),
                    assigned_to=unit_data.get('assignedTo', 'Unassigned'),
                    is_working=unit_data.get('isWorking', True),
                    issue_description=unit_data.get('issue')
                )
            
            return JsonResponse({'success': True, 'message': 'Lab updated successfully'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    
    return render(request, 'edit_lab.html', {'lab': lab})


@login_required
def view_lab_view(request):
    labs = Lab.objects.all()
    return render(request, 'view_lab.html', {'labs': labs})


@login_required
def download_data_view(request):
    format_type = request.GET.get('format')
    
    # If no format specified, show the download page
    if not format_type:
        return render(request, 'download_data.html')
    
    # If format is specified, trigger the appropriate download
    if format_type == 'csv':
        return download_csv(request)
    elif format_type == 'json':
        return download_json(request)
    elif format_type == 'pdf':
        return download_pdf(request)
    
    # If invalid format, show the page
    return render(request, 'download_data.html')


def download_csv(request):
    """Generate CSV export with detailed lab inventory data"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="lab_inventory_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"'
    
    writer = csv.writer(response)
    
    # Write header row
    writer.writerow([
        'Lab Name', 'Computers', 'Monitors', 'Mouse', 'Keyboards', 
        'Chairs', 'Cables', 'CPU Units', 'Issues', 'Future Requirements', 
        'Immediate Requirements', 'Computer Units Count', 'Working Units', 'Non-Working Units'
    ])
    
    labs = Lab.objects.all()
    for lab in labs:
        # Count computer units
        computer_units = ComputerUnit.objects.filter(lab=lab)
        working_units = computer_units.filter(is_working=True).count()
        non_working_units = computer_units.filter(is_working=False).count()
        
        writer.writerow([
            lab.lab_name,
            lab.num_computers,
            lab.num_monitors,
            lab.num_mouse,
            lab.num_keyboards,
            lab.num_chairs,
            lab.num_cables,
            lab.num_cpu,
            lab.issues_in_lab or '',
            lab.future_requirements or '',
            lab.immediate_requirements or '',
            computer_units.count(),
            working_units,
            non_working_units
        ])
    
    return response


def download_json(request):
    """Generate JSON export with complete lab inventory data"""
    labs = Lab.objects.all()
    data = {
        'export_info': {
            'generated_at': datetime.now().isoformat(),
            'total_labs': labs.count(),
            'format': 'lab_inventory_export'
        },
        'labs': []
    }
    
    for lab in labs:
        # Get computer units for this lab
        computer_units = ComputerUnit.objects.filter(lab=lab)
        working_units = computer_units.filter(is_working=True).count()
        non_working_units = computer_units.filter(is_working=False).count()
        
        lab_data = {
            'lab_info': {
                'id': lab.id,
                'name': lab.lab_name,
                'created_by': lab.created_by.email if lab.created_by else None,
                'created_at': lab.created_at.isoformat() if hasattr(lab, 'created_at') else None
            },
            'equipment_counts': {
                'computers': lab.num_computers,
                'monitors': lab.num_monitors,
                'mouse': lab.num_mouse,
                'keyboards': lab.num_keyboards,
                'chairs': lab.num_chairs,
                'cables': lab.num_cables,
                'cpu_units': lab.num_cpu
            },
            'requirements_and_issues': {
                'immediate_requirements': lab.immediate_requirements,
                'current_issues': lab.issues_in_lab,
                'future_requirements': lab.future_requirements
            },
            'computer_units_summary': {
                'total_units': computer_units.count(),
                'working_units': working_units,
                'non_working_units': non_working_units,
                'working_percentage': round((working_units / computer_units.count() * 100), 2) if computer_units.count() > 0 else 0
            },
            'detailed_inventory': lab.get_detailed_inventory()
        }
        data['labs'].append(lab_data)
    
    response = HttpResponse(json.dumps(data, indent=2), content_type='application/json')
    response['Content-Disposition'] = f'attachment; filename="lab_inventory_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json"'
    return response


def download_pdf(request):
    """Generate a professional PDF report of lab inventory"""
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="lab_inventory_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf"'
    
    # Create PDF document
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    
    # Get styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=1,  # Center alignment
        textColor=colors.darkblue
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.darkblue
    )
    
    # Build content
    story = []
    
    # Title
    story.append(Paragraph("LAB INVENTORY REPORT", title_style))
    story.append(Paragraph(f"Generated on: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}", styles['Normal']))
    story.append(Spacer(1, 20))
    
    # Get labs data
    labs = Lab.objects.all()
    
    if not labs.exists():
        story.append(Paragraph("No lab data available.", styles['Normal']))
    else:
        # Summary table
        story.append(Paragraph("LAB SUMMARY", heading_style))
        
        summary_data = [['Lab Name', 'Computers', 'Monitors', 'Chairs', 'CPU Units', 'Status']]
        
        for lab in labs:
            # Count working vs non-working computers
            computer_units = ComputerUnit.objects.filter(lab=lab)
            working_count = computer_units.filter(is_working=True).count()
            total_count = computer_units.count()
            status = f"{working_count}/{total_count} Working" if total_count > 0 else "No Units"
            
            summary_data.append([
                lab.lab_name,
                str(lab.num_computers),
                str(lab.num_monitors),
                str(lab.num_chairs),
                str(lab.num_cpu),
                status
            ])
        
        # Create summary table
        summary_table = Table(summary_data, colWidths=[1.5*inch, 0.8*inch, 0.8*inch, 0.8*inch, 0.8*inch, 1.2*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        
        story.append(summary_table)
        story.append(Spacer(1, 20))
        
        # Detailed lab information
        for lab in labs:
            story.append(Paragraph(f"DETAILED REPORT: {lab.lab_name}", heading_style))
            
            # Lab details
            lab_details = [
                ['Equipment', 'Count'],
                ['Computers', str(lab.num_computers)],
                ['Monitors', str(lab.num_monitors)],
                ['Mouse', str(lab.num_mouse)],
                ['Keyboards', str(lab.num_keyboards)],
                ['Chairs', str(lab.num_chairs)],
                ['Ethernet Cables', str(lab.num_cables)],
                ['CPU Units', str(lab.num_cpu)]
            ]
            
            lab_table = Table(lab_details, colWidths=[2*inch, 1*inch])
            lab_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            story.append(lab_table)
            story.append(Spacer(1, 10))
            
            # Requirements and Issues
            if lab.issues_in_lab or lab.future_requirements or lab.immediate_requirements:
                story.append(Paragraph("REQUIREMENTS & ISSUES", styles['Heading3']))
                
                if lab.immediate_requirements:
                    story.append(Paragraph(f"<b>Immediate Requirements:</b> {lab.immediate_requirements}", styles['Normal']))
                if lab.issues_in_lab:
                    story.append(Paragraph(f"<b>Current Issues:</b> {lab.issues_in_lab}", styles['Normal']))
                if lab.future_requirements:
                    story.append(Paragraph(f"<b>Future Requirements:</b> {lab.future_requirements}", styles['Normal']))
                
                story.append(Spacer(1, 10))
            
            # Computer units detail
            computer_units = ComputerUnit.objects.filter(lab=lab)
            if computer_units.exists():
                story.append(Paragraph("COMPUTER UNITS DETAIL", styles['Heading3']))
                
                units_data = [['Unit #', 'Assigned To', 'Status', 'Issues']]
                for unit in computer_units:
                    status = "Working" if unit.is_working else "Not Working"
                    issues = unit.issue or "None"
                    units_data.append([
                        str(unit.unit_number),
                        unit.assigned_to or "Unassigned",
                        status,
                        issues
                    ])
                
                units_table = Table(units_data, colWidths=[0.8*inch, 1.5*inch, 1*inch, 2*inch])
                units_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.black),
                    ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                    ('GRID', (0, 0), (-1, -1), 1, colors.black),
                    ('FONTSIZE', (0, 1), (-1, -1), 9)
                ]))
                
                story.append(units_table)
            
            story.append(Spacer(1, 20))
    
    # Build PDF
    doc.build(story)
    
    # Get PDF content
    pdf_content = buffer.getvalue()
    buffer.close()
    
    response.write(pdf_content)
    return response


# API Views
@csrf_exempt
def api_inventory(request):
    """API endpoint to get all labs with detailed inventory"""
    if request.method == 'GET':
        labs = Lab.objects.all()
        data = []
        
        for lab in labs:
            lab_dict = {
                'id': lab.id,
                'LAB_NAME': lab.lab_name,
                'COMPUTERS': lab.num_computers,
                'MONITORS': lab.num_monitors,
                'mouse': lab.num_mouse,
                'keyboard': lab.num_keyboards,
                'computer_chairs': lab.num_chairs,
                'ethernet_cables': lab.num_cables,
                'CPU_units': lab.num_cpu,
                'Lab_Requirements_and_Notes_Current_Issues_in_Lab': lab.issues_in_lab or '',
                'Future_Requirements': lab.future_requirements or '',
                'Immediate_Requirements': lab.immediate_requirements or '',
                'detailed_inventory': lab.get_detailed_inventory()
            }
            data.append(lab_dict)
        
    return JsonResponse(data, safe=False)

    

@csrf_exempt
def api_create_lab(request):
    """API endpoint to create a new lab"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            lab = Lab.objects.create(
                lab_name=data.get('labName'),
                num_computers=data.get('numComputers', 0),
                num_monitors=data.get('numMonitors', 0),
                num_mouse=data.get('numMouse', 0),
                num_keyboards=data.get('numKeyboards', 0),
                num_chairs=data.get('numChairs', 0),
                num_cables=data.get('numCables', 0),
                num_cpu=data.get('numCpu', 0),
                issues_in_lab=data.get('issuesInLab', ''),
                future_requirements=data.get('futureRequirements', ''),
                immediate_requirements=data.get('immediateRequirements', '')
            )
            
            detailed_inventory = data.get('detailedInventory', [])
            for unit_data in detailed_inventory:
                ComputerUnit.objects.create(
                    lab=lab,
                    unit_number=unit_data.get('unit'),
                    assigned_to=unit_data.get('assignedTo', 'Unassigned'),
                    is_working=unit_data.get('isWorking', True),
                    issue_description=unit_data.get('issue')
                )
            
            return JsonResponse({'success': True, 'message': 'Lab created successfully', 'lab_id': lab.id})
        except Exception as e:
            return JsonResponse({'success': False, 'message': str(e)}, status=400)
    
    return JsonResponse({'detail': 'Method not allowed'}, status=405)


# Basic page renders
def login_signup(request):
    return render(request, 'login_signup.html')


@login_required
def create_lab(request):
    return render(request, 'create_lab.html')


@login_required
def edit_lab(request):
    return render(request, 'edit_lab.html')


def download_data(request):
    return render(request, 'download_data.html')


def forgot_password(request):
    return render(request, 'forgot_password.html')


@login_required
def view_lab(request):
    return render(request, 'view_lab.html')


@login_required
def home(request):
    return redirect('/dashboard/')


@login_required
def dashboard(request):
    labs = Lab.objects.all()
    return render(request, 'dashboard.html', {'labs': labs})


