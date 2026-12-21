
resource "aws_cloudwatch_metric_alarm" "high_cpu" {
  alarm_name        = "self-healing-high-cpu-alarm"
  alarm_description = "Triggers when EC2 CPU utilization exceeds 80%."

  comparison_operator = "GreaterThanThreshold"
  evaluation_periods  = 2
  metric_name         = "CPUUtilization"
  namespace           = "AWS/EC2"
  period              = 300
  statistic           = "Average"
  threshold           = 80

  dimensions = {
    InstanceId = aws_instance.monitor.id
  }

  alarm_actions = [
    aws_sns_topic.alerts.arn
  ]

  ok_actions = [
    aws_sns_topic.alerts.arn
  ]

  treat_missing_data = "notBreaching"
}
