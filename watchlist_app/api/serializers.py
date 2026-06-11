from rest_framework import serializers
from watchlist_app.models import WhatchList,StreamPlatform,Review




class ReviewSerializer(serializers.ModelSerializer):

    review_user = serializers.StringRelatedField(read_only=True)


    class Meta:
        model = Review
        exclude = ('watchlist',)
        # fields = "__all__"




## this lines about MODEL SERIALIZER
class WatchListSerializer(serializers.ModelSerializer):
    # reviews = ReviewSerializer(many=True,read_only=True)

    # print("WATCHLIST SERIALIZER LOADED>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    platform_name = serializers.ReadOnlyField(source='platform.name')

    class Meta:
        model = WhatchList
        fields = "__all__"



    #after i do not needed this validations for IMDB projects
    # def get_len_name(self,object):
    #     return len(object.name)



    # def validate(self,data):
    #     if data['name'] == data['description']:
    #         raise serializers.ValidationError("do not be the same and name too short")
    #     return data    
    

    # def validate_name(self,value):

    #     if len(value) < 3:
    #         raise serializers.ValidationError("Name is too short")
        
    #     return value




class StreamPlatformSerializer(serializers.ModelSerializer):

    watchlist = WatchListSerializer(many=True, read_only=True)
    # watchlist = serializers.StringRelatedField(many=True)
    # watchlist = serializers.PrimaryKeyRelatedField(many=True,read_only=True)
    # watchlist = serializers.HyperlinkedRelatedField(
    #     many=True,
    #     read_only=True,
    #     view_name='movie-detail'
    # )


    # watchlist = serializers.HyperlinkedIdentityField(view_name='movie-detail')

    class Meta:

        model = StreamPlatform
        fields = "__all__"
        extra_kwargs = {'url': {'view_name': 'stream-detail'}}





###this is about serializer
# class MovieSerializers(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     name = serializers.CharField(max_length=100)
#     description = serializers.CharField()
#     active = serializers.BooleanField() 


#     def create(self,validated_data):
#         return Movie.objects.create(**validated_data)
    

#     def update(self,instance,validated_data):
#         instance.name = validated_data.get("name",instance.name)
#         instance.description = validated_data.get('description',instance.description)
#         instance.active = validated_data.get('active',instance.active)
#         instance.save()
#         return instance
    

#     def validate_name(self,value):

#         if len(value) < 3:
#             raise serializers.ValidationError("Name is too short")
        
#         return value
    

#     def validate(self,data):
#         if data['name'] == data['description']:
#             raise serializers.ValidationError("do not be the same and name too short")
#         return data
    




