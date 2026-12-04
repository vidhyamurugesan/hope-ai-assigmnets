import numpy as np
import pandas as pd
class Univariate():
    def QuanQual(dataset):
        quan=[]
        qual=[]
        for columnName in dataset.columns:
            if dataset[columnName].dtype == 'str':
                qual.append(columnName)
            else:
                quan.append(columnName)
                
        return qual,quan
        
    def Percentile(descriptive,dataset,quan):
        for columnName in quan:
            descriptive.loc['Mean',columnName] = dataset[columnName].mean()
            descriptive.loc['Median',columnName] = dataset[columnName].median()
            descriptive.loc['mode',columnName] = dataset[columnName].mode()[0]
            descriptive.loc['Q1:25th',columnName] = dataset.describe()[columnName]['25%']
            descriptive.loc['Q2:50th',columnName] = dataset.describe()[columnName]['50%']
            descriptive.loc['Q3:75th',columnName] = dataset.describe()[columnName]['75%']
            descriptive.loc['99th',columnName] = np.percentile(dataset[columnName],99)
            descriptive.loc['Q4:100th',columnName] = dataset.describe()[columnName]['max']
            descriptive.loc['IQR',columnName] =  descriptive.loc['Q3:75th',columnName] -  descriptive.loc['Q1:25th',columnName]
            descriptive.loc['1.5 rule',columnName] = 1.5*descriptive.loc['IQR',columnName]
            descriptive.loc['Lesser',columnName] = descriptive.loc['Q1:25th',columnName]-descriptive.loc['1.5 rule',columnName]
            descriptive.loc['Greater',columnName] = descriptive.loc['Q3:75th',columnName]+descriptive.loc['1.5 rule',columnName]
            descriptive.loc['Min',columnName] = dataset[columnName].min()
            descriptive.loc['Max',columnName] = dataset[columnName].max()
            descriptive.loc['Skew',columnName] = dataset[columnName].skew()
            descriptive.loc['kurtosis',columnName] = dataset[columnName].kurtosis()
        return descriptive

    def freqTable(columName,dataset):
        freqTable=pd.DataFrame()
        freqTable['Unique_value']=dataset[columName].value_counts().index
        freqTable['Frequency']=dataset[columName].value_counts().values
        freqTable['Relative_Freq']=(freqTable['Frequency']/len(dataset))
        freqTable['Cumsum']=freqTable['Relative_Freq'].cumsum()
        return freqTable
    
    def findOutlier(quan,descriptive):
        lesser=[]          
        greater=[]
        for columnName in quan:
            if(descriptive.loc['Min',columnName] < descriptive.loc['Lesser',columnName]):
                lesser.append(columnName)
            if(descriptive.loc['Max',columnName] > descriptive.loc['Greater',columnName]):
                greater.append(columnName)  
        return lesser,greater
        
    def replaceOutliers(dataset,descriptive,lesser,greater):
        for columnName in lesser:
            dataset.loc[
                dataset[columnName] < descriptive.loc['Lesser', columnName],
                columnName
            ] = descriptive.loc['Lesser', columnName]
        
        for columnName in greater:
            dataset.loc[
                dataset[columnName] > descriptive.loc['Greater', columnName],
                columnName
            ] = descriptive.loc['Greater', columnName]
        return dataset