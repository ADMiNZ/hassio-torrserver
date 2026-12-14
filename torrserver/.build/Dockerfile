FROM node:20-alpine AS front
RUN apk add --no-cache curl
ARG SERVER_COMMIT=affc5e1ff8d89b87c6a827e4e50e0f98661159f4
RUN mkdir /source && curl -fsSL https://github.com/ADMiNZ/TorrServer/archive/${SERVER_COMMIT}.tar.gz | tar -xz --strip-components=1 -C /source
COPY customize/ /source/
WORKDIR /source/web
ENV REACT_APP_SERVER_HOST="."
ENV NODE_OPTIONS=--openssl-legacy-provider
RUN yarn install --frozen-lockfile && yarn build && rm -rf node_modules /usr/local/share/.cache/yarn

FROM golang:1.27.1-alpine AS builder
RUN apk add --no-cache git
COPY --from=front /source/server /source/server
COPY --from=front /source/web/build /source/web/build
COPY --from=front /source/gen_web.go /source/gen_web.go
WORKDIR /source
RUN go run gen_web.go
WORKDIR /source/server
RUN go test ./web/waf
ARG SERVER_VERSION=MatriX.152.VME.HA.1
RUN mkdir /out && CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -tags=nosqlite -trimpath -ldflags="-s -w -checklinkname=0 -X server/version.Version=${SERVER_VERSION}" -o /out/TorrServer-linux-amd64 ./cmd
RUN CGO_ENABLED=0 GOOS=linux GOARCH=arm64 go build -tags=nosqlite -trimpath -ldflags="-s -w -checklinkname=0 -X server/version.Version=${SERVER_VERSION}" -o /out/TorrServer-linux-arm64 ./cmd
FROM scratch AS binaries
COPY --from=builder /out/ /
