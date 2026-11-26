from pycelonis.pql import PQLColumn, PQLFilter


def detect_time_outliers(task_duration, time_distance, temp_profile_dur, temp_profile_dis, k):
    """
    Detect time outliers using Box plot method.

    Parameters:
    - task_duration: DataFrame with case_id, activity, and task_duration.
    - time_distance: DataFrame with case_id, start_activity, end_activity, and temporal_distance.
    - temp_profile_dur: DataFrame with statistical information about task durations.
    - temp_profile_dis: DataFrame with statistical information about temporal distances.
    - k: Threshold for Box plot method.

    Returns:
    - Lists of normal and anomaly values for both task duration and time distance.
    """
    normal_dur = list()
    anomaly_dur = list()
    normal_dis = list()
    anomaly_dis = list()

    # Find anomalies in task_duration using Box plot
    if task_duration is not None and temp_profile_dur is not None:
        for _, line in task_duration.iterrows():
            activity = line['activity']
            y = temp_profile_dur.loc[temp_profile_dur['Activity'] == activity]

            if not y.empty:
                q1 = y['25%_task_duration(min)'].values[0]
                q3 = y['75%_task_duration(min)'].values[0]
                iqr = q3 - q1
                lower_bound = q1 - k * iqr
                upper_bound = q3 + k * iqr

                if line['task_duration(min)'] < lower_bound or line['task_duration(min)'] > upper_bound:
                    anomaly_dur.append(line)
                else:
                    normal_dur.append(line)
            else:
                anomaly_dur.append(line)

    # Find anomalies in time_distance using Box plot
    if time_distance is not None and temp_profile_dis is not None:
        for _, line in time_distance.iterrows():
            start = line['start_activity']
            end = line['end_activity']
            y = temp_profile_dis.loc[
                (temp_profile_dis['Start_Activity'] == start) & (temp_profile_dis['End_Activity'] == end)
            ]

            if not y.empty:
                q1 = y['25%_temporal_distance(min)'].values[0]
                q3 = y['75%_temporal_distance(min)'].values[0]
                iqr = q3 - q1
                lower_bound = q1 - k * iqr
                upper_bound = q3 + k * iqr

                if line['temporal_distance(min)'] < lower_bound or line['temporal_distance(min)'] > upper_bound:
                    anomaly_dis.append(line)
                else:
                    normal_dis.append(line)
            else:
                anomaly_dis.append(line)

    return normal_dur, anomaly_dur, normal_dis, anomaly_dis
