from deep_learning.script import predict_cnn, predict_tl, predict_both

print(predict_cnn("deep_learning/images.jpeg"))
print(predict_tl("deep_learning/images.jpeg"))
print(predict_both("deep_learning/images.jpeg"))