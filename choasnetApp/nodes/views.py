from django.shortcuts import render, redirect, get_object_or_404
from .models import Node
import random
def home(request):
    nodes = Node.objects.order_by('-created_at')[:50]
    # system messages
    messages = [
        'Routing through dust...',
        'Packet lost. Trying again...',
        'Node heartbeat unstable.',
        'Server chewing on its own logs.'
    ]
    return render(request, 'index.html', {'nodes': nodes, 'messages': messages})
def create_node(request):
    if request.method == 'POST':
        title = request.POST.get('title','Untitled Node')
        content = request.POST.get('content','')
        color = request.POST.get('color','#0f0f0f')
        Node.objects.create(title=title, content=content, color=color)
        return redirect('home')
    return render(request, 'create.html')
def view_node(request, node_id):
    node = get_object_or_404(Node, id=node_id)
    if node.random_fail():
        return render(request, 'error.html', {'reason': 'Node evaporated during the last patch.'})
    return render(request, 'node.html', {'node': node})
def random_node(request):
    nodes = list(Node.objects.all())
    if not nodes:
        return redirect('home')
    node = random.choice(nodes)
    return redirect('view_node', node_id=node.id)
