from django.shortcuts import render
from django.http import JsonResponse
from apps.neo4j_db import neo4j_db

def user_list(request):
    """List all users"""
    query = "MATCH (u:User) RETURN u.id, u.name, u.email"
    users = neo4j_db.query(query)
    return render(request, 'users/list.html', {'users': users})

def user_create(request):
    """Create a new user"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        query = "CREATE (u:User {id: randomUUID(), name: $name, email: $email}) RETURN u"
        neo4j_db.query(query, {'name': name, 'email': email})
        return JsonResponse({'status': 'User created'})
    return render(request, 'users/create.html')