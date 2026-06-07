from rest_framework.decorators import api_view
from .serializers import RegistrationSerializer
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status




@api_view(['POST',])
def logout_view(request):

    if request.method == 'POST':
        request.user.auth_token.delete()
        return Response({"response":"Logged out successfully"},status=status.HTTP_200_OK)






@api_view(['POST',])
def registration_view(request):

    if request.method == 'POST':
        serializer = RegistrationSerializer(data=request.data)


        data = {}

        if serializer.is_valid():
            account = serializer.save()

            data['username'] = account.username
            data['email'] = account.email
            data['response'] = "her sey bomba kimi" 

            # create a token for the new user
            token = Token.objects.get(user=account).key
            data['token'] = token

            # create a token for the new user using JWT
            # refresh  = RefreshToken.for_user(account)
            # data["token"] =  {
            #     'refresh': str(refresh),
            #     'access': str(refresh.access_token),
            # }


        else:

            data = serializer.errors    


        return Response(data,status=status.HTTP_201_CREATED)
    


