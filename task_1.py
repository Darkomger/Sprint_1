time_values = '1h 45m,360s,25m,30m 120s,2h 60s'
sum_time = 0

for time in time_values.split(','):
    values = time.split()
    for v in values:
        if 'h' in v and int(v.replace('h','')) > 0:
            sum_time += int(v.replace('h','')) * 60
        if 'm' in v and int(v.replace('m','')) > 0:
            sum_time += int(v.replace('m',''))
        if 's' in v and int(v.replace('s','')) % 60 == 0:
            sum_time += int(v.replace('s','')) // 60
print(sum_time)