import pickle

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import numpy as np


data_dict = pickle.load(open('./data.pkl', 'rb'))
data_list=data_dict['data']
labels_list=data_dict['labels']
cnt=0
data=[]
labels=[]
for i in range(len(data_list)):
    if len(data_list[i])==42:
        data.append(data_list[i])
        labels.append(labels_list[i])
        

        cnt+=1
print(cnt)
data = np.asarray(data)
labels = np.asarray(labels)
# data = np.asarray(data_dict['data'])

# labels = np.asarray(data_dict['labels'])
x_train, x_test, y_train, y_test = train_test_split(
    data, labels, test_size=0.2, shuffle=True, stratify=labels)

model = RandomForestClassifier()

model.fit(x_train, y_train)

y_predict = model.predict(x_test)

score = accuracy_score(y_predict, y_test)

print('{}% of samples were classified correctly !'.format(score * 100))

f = open('model2.p', 'wb')
pickle.dump({'model': model}, f)
f.close()
