output "servers" {
  value = [
    aws_instance.app01.tags.Name,
    aws_instance.app02.tags.Name,
    aws_instance.app03.tags.Name
  ]
}