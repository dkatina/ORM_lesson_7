from sqlalchemy import Column, Float, create_engine, Integer, String, ForeignKey, DateTime, Table, null
from sqlalchemy.orm import relationship, Mapped, mapped_column, declarative_base
from datetime import datetime

Base = declarative_base()

engine = create_engine('sqlite:///socials.db')

following = Table(
    'following',
    Base.metadata,
    Column('follower_id', Integer, ForeignKey('users.id')),
    Column('followed_id', Integer, ForeignKey('users.id'))
)

likes = Table(
    'likes',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id')),
    Column('post_id', Integer, ForeignKey('posts.id'))
)


class Users(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(80), nullable=False, unique=True)
    bio: Mapped[str] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now())
    email: Mapped[str] = mapped_column(String(360), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(100), nullable=False)

    posts: Mapped[list['Posts']] = relationship('Posts', back_populates='user')


class Posts(Base):
    __tablename__ = 'posts'

    id: Mapped[int] = mapped_column(primary_key=True)
    img: Mapped[str] = mapped_column(String(250), nullable=False)
    caption: Mapped[str] = mapped_column(String(225), nullable=True)
    location: Mapped[float] = mapped_column(Float, nullable=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('users.id'), nullable=False) #FK's need the table name they are pointing to, and the field
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now())

    user: Mapped['Users'] = relationship('Users', back_populates='posts')

#Build db
Base.metadata.create_all(bind=engine)