from collections import defaultdict
import heapq
class Twitter:

    def __init__(self):
        self.time = 0
        self.followers = defaultdict(set)
        self.tweets = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int):

        self.tweets[userId].append([self.time,tweetId])
        self.time -= 1
    def getNewsFeed(self, userId: int) :
        l = []
        res = []
        heapq.heapify(l)
        self.followers[userId].add(userId)
        for followee in self.followers[userId]:
            if followee in self.tweets:
                index = len(self.tweets[userId]) - 1
                count, tweetID = self.tweets[followee][index]
                heapq.heappush(l,[count, tweetID, followee, index - 1])

        while l  and len(res) < 10:
            count, tweetID, followee, index = heapq.heappop(l)
            res.append(tweetID)
            if index >= 0:
                count, tweetID = self.tweets[followee][index]
                heapq.heappush(l, [count, tweetID, followee, index - 1])
        return res


    def follow(self, followerId: int, followeeId: int):
        self.followers[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int):
        if followerId in self.followers:
            self.followers[followerId].remove(followeeId)
# Create Twitter object
obj = Twitter()

# Call functions in order
print(obj.postTweet(1, 10))       # -> None
print(obj.postTweet(2, 20))       # -> None
print(obj.getNewsFeed(1))         # -> [10]
print(obj.getNewsFeed(2))         # -> [20]
print(obj.follow(1, 2))           # -> None
print(obj.getNewsFeed(1))         # -> [20, 10]
print(obj.getNewsFeed(2))         # -> [20]
print(obj.unfollow(1, 2))         # -> None
print(obj.getNewsFeed(1))         # -> [10]

