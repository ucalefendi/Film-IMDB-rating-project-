from django.test import TestCase

from rest_framework.test import APITestCase
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

from watchlist_app.models import StreamPlatform,WhatchList,Review
from watchlist_app.api import serializers

class StreamPlatformTestCase(APITestCase):


    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword')
        self.token = Token.objects.get(user__username=self.user.username)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)


        self.stream_platform = StreamPlatform.objects.create(
            name="Netflix",
            about="A popular streaming platform",
            website="https://www.netflix.com"
        )


    def test_create_stream_platform(self):
        
        data = {
            "name": "Netflix",
            "about": "A popular streaming platform",
            "website": "https://www.netflix.com"
        }

        response = self.client.post(reverse('stream'), data)
        # print("Show response>>>>>>>>>>>>>>>>",response.data)

        self.assertEqual(response.status_code, status.HTTP_200_OK)



    def test_streamplatform_list(self):
        response = self.client.get(reverse('stream'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)



    def test_streamplatform_detail(self):


        response = self.client.get(reverse('stream-detail',kwargs={'pk': self.stream_platform.id}))
        # print("Show response>>>>>>>>>>>>>>>>",response.data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)





# class WatchListTestCase(APITestCase):

#     def setUp(self):
#         self.user = User.objects.create_user(username='testuser', password='testpassword')
#         self.token = Token.objects.get(user__username=self.user.username)
#         self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

#         self.stream_platform = StreamPlatform.objects.create(
#             name="vaqiffilms",
#             about="A popular streaming platform",
#             website="https://www.vaqiffilms.com"
#         )

#     def test_watchlist_create(self):
#         data = {
#             "title": "Inception",
#             "storyline": "A mind-bending thriller",
#             "platform": self.stream_platform,
#             "active": True
#         }

#         response = self.client.post(reverse('movie-list'),data)
#         self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

