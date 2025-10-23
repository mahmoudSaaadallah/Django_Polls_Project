
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, Http404, HttpResponseRedirect
from django.urls import reverse
from django.db.models import F
from .models import Question, Choice
from django.utils import timezone
from django.views import generic
# Create your views here.
# def index(request):
#     # latest_question_list = Question.objects.order_by('-pub_date')[:5]
#     # context = {'latest_question_list':latest_question_list}
#     # return render(request, 'polls/index.html', context)
#     latest_question_list = Question.objects.filter(
#         pub_date__lte = timezone.now()
#     ).order_by('-pub_date')[:5]
#     context = {'latest_question_list' : latest_question_list}
#     return render(request, 'polls/index.html', context)

## This is the emplementation for CBV
class IndexView(generic.ListView):
    template_name = 'polls/index.html'
    context_object_name = 'latest_question_list'

    def get_queryset(self):
        return Question.objects.filter(
            pub_date__lte = timezone.now()
        ).order_by('-pub_date')[:5]
    
# def detail(request, question_id):
#     question = get_object_or_404(Question, pk = question_id)
#     context = {"question":question}
#     return render(request, 'polls/detail.html', context)

# def detail(request, question_id):
#     try:
#       question = get_object_or_404(Question, pk = question_id)
#     except Question.DoesNotExist:
#       raise Http404("Question doesn't exist")
#     context = {"question":question}
#     return render(request, 'polls/detail.html', context)

## Impelement CBV for Details
class DetailView(generic.DetailView):
    model = Question
    template_name = 'polls/detail.html'

    def get_queryset(self):
        return Question.objects.filter(pub_date__lte = timezone.now())
    pass


# def results(request, question_id):
#     # Retrieve the question and render the results template
#     question = get_object_or_404(Question, pk=question_id)
#     return render(request, 'polls/results.html', {'question': question})

# impelement CBV for results
class ResultView(generic.DetailView):
    model = Question
    template_name = 'polls/results.html'
    

def vote(request, question_id):
    question = get_object_or_404(Question, pk = question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except(KeyError, Choice.DoesNotExist):
        return render(request, 'polls/detail.html',{
            'question': question,
            'error_message': "You didn't select a choice",
        })
    else:
        selected_choice.votes = F('votes') + 1 
        selected_choice.save()
        return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))
    