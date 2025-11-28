# from django.shortcuts import render
# # django.views.genericからTemplateViewをインポート
from django.views.generic import TemplateView, ListView
# from django.views.generic import CreateView
# from django.urls import reverse_lazy
# from .forms import GameguidePostForm,CommentForm
# from django.utils.decorators import method_decorator
# from django.contrib.auth.decorators import login_required
# from .models import GameguidePost
# from django.views.generic import DetailView
# from django.views.generic import DeleteView

# from django.shortcuts import render, get_object_or_404
# from .models import GameguidePost  # モデル名は仮定

# from django.shortcuts import render, get_object_or_404
# from .models import GameguidePost
# from .forms import CommentForm  # コメントフォームを使う場合


# from django.shortcuts import render, get_object_or_404
# from .models import GameguidePost
# from .forms import CommentForm  # コメントフォームを使う場合

# def gameguide_detail(request, pk):
#     guide = get_object_or_404(GameguidePost, pk=pk)

#     # # コメントフォームの処理（POST対応）
#     # if request.method == "POST":
#     #     form = CommentForm(request.POST)
#     #     if form.is_valid():
#     #         comment = form.save(commit=False)
#     #         comment.gameguide = guide
#     #         comment.save()
#     # else:
#     #     form = CommentForm()

#         # コメントフォーム送信時（POST）
#     if request.method == "POST":
#         cform = CommentForm(request.POST)
#         if cform.is_valid():
#             comment = cform.save(commit=False)  # まだ保存しない
#             comment.guide = guide               # どの記事へのコメントか紐付け
#             comment.save()                      # 保存
#             return redirect('gameguide_detail', pk=guide.pk)

#      # ページを普通に開いたとき（GET）
#     else:
#         cform = CommentForm()

#     return render(request, 'gameguide/gameguide_detail.html', {
#         'gameguide': guide,
#         'comments': comments,
#         'cform': cform,
#     })

#     # ✅ここで必ずcontextを定義
#     context = {
#         "object": guide,        # テンプレートで {{ object }} を使うため
#         "comment_form": form    # コメントフォームを渡す
#     }

#     return render(request, "gameguide/gameguide_detail.html", context)


# # def gameguide_detail(request, pk):
# #     guide = get_object_or_404(GameguidePost, pk=pk)
# #     context = {
# #         "guide": guide
# #     }
# #     return render(request, "gameguide/gameguide_detail.html", context)

 
# class IndexView(ListView):
#     '''トップページのビュー
#     '''
#     # index.htmlをレンダリングする
#     template_name ='index.html'
#     queryset = GameguidePost.objects.order_by('-posted_at')
#     paginate_by = 9

# @method_decorator(login_required, name='dispatch')
# class CreatePhotoView(CreateView):
#     form_class = GameguidePostForm
#     template_name = "post_gameguide.html"
#     success_url = reverse_lazy('gameguide:post_done')

#     def form_valid(self, form):
#         postdata = form.save(commit=False)
#         postdata.user = self.request.user
#         postdata.save()
#         return super().form_valid(form)
    
# class PostSuccessView(TemplateView):
#     template_name = 'post_success.html'

# class CategoryView(ListView):
#     template_name = 'index.html'
#     paginate_by = 9
#     def get_queryset(self):
#         category_id = self.kwargs['category']
#         categories = GameguidePost.objects.filter(category = category_id).order_by('-posted_at')
#         return categories

# class UserView(ListView):
#      template_name = 'index.html'
#     #  paginate_by = 9
#      def get_queryset(self):
#          user_id = self.kwargs['user']
#          user_list = GameguidePost.objects.filter(
#              user = user_id).order_by('-posted_at')
#          return user_list
    
# class DetailView(DetailView):
#     template_name = 'gamegude_detail.html'
#     model = GameguidePost


# class GameguideDeleteView(DeleteView):
#     model = GameguidePost
#     template_name = 'gameguide_delete.html'
#     success_url = reverse_lazy('gameguide:mypage')
#     def delete(self, request, *args, **kwargs):
#         return super().delete(request, *args, **kwargs)
    
# class MypageView(ListView):
#     template_name = 'mypage.html'
#     paginate_by = 9
#     def get_queryset(self):
#         queryset = GameguidePost.objects.filter(
#             user = self.request.user).order_by('-posted_at')
#         return queryset
    
# # def gameguide_detail(request, pk):
# #     guide = get_object_or_404(GameguidePost, pk=pk)
# #     comments = guide.comments.order_by('-created_at')
# #     return render(request, "gameguide/gameguide_detail.html", context)

#     # # コメントフォーム送信時（POST）
#     # if request.method == "POST":
#     #     cform = CommentForm(request.POST)
#     #     if cform.is_valid():
#     #         comment = cform.save(commit=False)  # まだ保存しない
#     #         comment.guide = guide               # どの記事へのコメントか紐付け
#     #         comment.save()                      # 保存
#     #         return redirect('gameguide_detail', pk=guide.pk)

#     # # ページを普通に開いたとき（GET）
#     # else:
#     #     cform = CommentForm()

#     # return render(request, 'gameguide/gameguide_detail.html', {
#     #     'gameguide': guide,
#     #     'comments': comments,
#     #     'cform': cform,
#     # })


from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView, ListView, CreateView, DetailView, DeleteView
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .models import GameguidePost
from .forms import GameguidePostForm, CommentForm

# トップページ
class IndexView(ListView):
    template_name = 'index.html'
    queryset = GameguidePost.objects.order_by('-posted_at')
    # paginate_by = 9

@method_decorator(login_required, name='dispatch')
class CreatePhotoView(CreateView):
    form_class = GameguidePostForm
    template_name = "post_gameguide.html"
    success_url = reverse_lazy('gameguide:post_done')

    def form_valid(self, form):
        postdata = form.save(commit=False)
        postdata.user = self.request.user
        postdata.save()
        return super().form_valid(form)

class PostSuccessView(TemplateView):
    template_name = 'post_success.html'


class UserView(ListView):
     template_name = 'index.html'

     def get_queryset(self):
         user_id = self.kwargs['user']
         user_list = GameguidePost.objects.filter(
             user = user_id).order_by('-posted_at')
         return user_list

# class UserView(ListView):
#      template_name = 'index.html'
#     # paginate_by = 9

#     def get_queryset(self):
#         user_id = self.kwargs['user']


from django.views.generic import DeleteView
from django.urls import reverse_lazy
from .models import GameguidePost

class GameguideDeleteView(DeleteView):
    model = GameguidePost
    template_name = 'gameguide_delete.html'
    success_url = reverse_lazy('gameguide:mypage')

    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)


class MypageView(ListView):
    template_name = 'mypage.html'
    # paginate_by = 9

    def get_queryset(self):
        return GameguidePost.objects.filter(user=self.request.user).order_by('-posted_at')



# 詳細ページ（コメント対応）
def gameguide_detail(request, pk):
    guide = get_object_or_404(GameguidePost, pk=pk)
    comments = guide.comments.order_by('-created_at')

    if request.method == "POST":
        cform = CommentForm(request.POST)
        if cform.is_valid():
            comment = cform.save(commit=False)
            comment.guide = guide
            comment.save()
            return redirect('gameguide_detail', pk=guide.pk)
    else:
        cform = CommentForm()

    context = {
        'object': guide,
        'comments': comments,
        'comment_form': cform,
    }
    return render(request, 'gameguide/gameguide_detail.html', context)


